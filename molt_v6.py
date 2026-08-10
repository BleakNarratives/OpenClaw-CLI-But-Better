#!/usr/bin/env python3
"""
Molt v6 - headless recursive improvement runner.

This wrapper keeps the original Molt project untouched, runs model-backed
iterations, and writes accepted improvement candidates to nested JSON artifacts
for Gemini CLI, Codex, OpenCode, or other review/diff tools.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import importlib
import json
import os
import re
import sys
import tempfile
import time
import traceback
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


DEFAULT_MOLT_ROOT = Path(
    "/storage/ED7B-AD5A/root_2026/MoltBleak/incorp/MoltBleak"
)
PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "runs" / "cli_assessment" / "improvement_packages"


@dataclass
class Candidate:
    iteration: int
    score: float
    accepted: bool
    output: str
    reason: str
    output_sha256: str
    extracted_code: Optional[str] = None
    proposed_full_text: Optional[str] = None
    proposed_sha256: Optional[str] = None
    diff: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RunReport:
    schema: str
    created_at: str
    task: str
    status: str
    run_id: str
    molt_root: str
    target_file: Optional[str]
    target_sha256: Optional[str]
    iterations_requested: int
    accepted_count: int
    best_score: float
    candidates: List[Dict[str, Any]]
    errors: List[Dict[str, Any]]
    reviewer_instructions: Dict[str, Any]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def stable_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def slugify(value: str, fallback: str = "molt-task") -> str:
    slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", value.strip().lower()).strip("-._")
    return (slug or fallback)[:72]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def atomic_write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, sort_keys=True, ensure_ascii=False)
            handle.write("\n")
        Path(tmp_name).replace(path)
    except Exception:
        try:
            Path(tmp_name).unlink(missing_ok=True)
        finally:
            raise


def configure_imports(molt_root: Path) -> None:
    candidates = [molt_root, molt_root / "src"]
    for candidate in reversed(candidates):
        value = str(candidate)
        if candidate.exists() and value not in sys.path:
            sys.path.insert(0, value)


def load_json_file(path: Optional[Path]) -> Dict[str, Any]:
    if not path:
        return {}
    if not path.exists():
        raise FileNotFoundError(f"JSON config file does not exist: {path}")
    return json.loads(read_text(path))


def build_task(args: argparse.Namespace, target_text: Optional[str]) -> str:
    parts = [args.task.strip()]
    if args.target_file:
        parts.append(f"Target file: {args.target_file}")
    if target_text and args.include_target:
        max_chars = max(500, args.max_target_chars)
        excerpt = target_text[:max_chars]
        parts.append(
            "Current target code follows. Return a complete improved replacement "
            "or a clearly fenced code block when appropriate.\n\n"
            f"```text\n{excerpt}\n```"
        )
    return "\n\n".join(part for part in parts if part)


def extract_fenced_code(output: str) -> Optional[str]:
    matches = re.findall(r"```(?:[a-zA-Z0-9_+.-]+)?\s*\n(.*?)```", output, flags=re.DOTALL)
    if not matches:
        return None
    return max((match.strip("\n") for match in matches), key=len).strip()


def looks_like_full_replacement(code: str, target_text: str) -> bool:
    if not code.strip():
        return False
    if len(code) < max(120, len(target_text) * 0.20):
        return False
    code_markers = ("def ", "class ", "import ", "from ", "#!/", "if __name__")
    return any(marker in code for marker in code_markers)


def make_diff(target_path: Path, old_text: str, new_text: str) -> str:
    return "".join(
        difflib.unified_diff(
            old_text.splitlines(keepends=True),
            new_text.splitlines(keepends=True),
            fromfile=str(target_path),
            tofile=f"{target_path} (molt-v6 candidate)",
            lineterm="",
        )
    )


def normalize_score(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def candidate_from_result(
    result: Dict[str, Any],
    best_score: float,
    target_path: Optional[Path],
    target_text: Optional[str],
    min_score: float,
) -> Tuple[Candidate, float]:
    output = str(result.get("output") or result.get("response") or "")
    score = normalize_score(result.get("score"))
    iteration = int(result.get("iteration") or 0)
    is_marked_improvement = bool(result.get("is_improvement"))
    has_error = bool(result.get("error")) or output.startswith("Error during")
    accepted = (not has_error) and score >= min_score and (is_marked_improvement or score > best_score)
    reason = "score improved over previous best"
    if has_error:
        reason = "model/backend error; candidate rejected"
    if not accepted:
        reason = reason if has_error else f"score {score:.3f} did not pass threshold/best score"

    extracted = extract_fenced_code(output)
    proposed = None
    proposed_hash = None
    diff = None
    if accepted and target_path and target_text is not None:
        if extracted and looks_like_full_replacement(extracted, target_text):
            proposed = extracted + ("\n" if not extracted.endswith("\n") else "")
            proposed_hash = stable_hash(proposed)
            diff = make_diff(target_path, target_text, proposed)
        else:
            reason += "; no full replacement detected, reviewer should inspect output"

    candidate = Candidate(
        iteration=iteration,
        score=score,
        accepted=accepted,
        output=output,
        reason=reason,
        output_sha256=stable_hash(output),
        extracted_code=extracted,
        proposed_full_text=proposed,
        proposed_sha256=proposed_hash,
        diff=diff,
        metadata={
            "raw_keys": sorted(result.keys()),
            "source_error": result.get("error"),
        },
    )
    return candidate, max(best_score, score if accepted else best_score)


class MoltV6Runner:
    def __init__(self, molt_root: Path, config: Dict[str, Any], quiet: bool = False):
        self.molt_root = molt_root.resolve()
        self.config = config
        self.quiet = quiet
        configure_imports(self.molt_root)

    def _log(self, message: str) -> None:
        if not self.quiet:
            print(message, file=sys.stderr)

    def run_iterations(self, task: str, iterations: int) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        errors: List[Dict[str, Any]] = []
        try:
            iterator_mod = importlib.import_module("src.core.iterate")
            bridge_mod = importlib.import_module("src.core.ollama_bridge")
            ollama = bridge_mod.OllamaClient(
                host=self.config.get("ollama_host", "http://127.0.0.1:11434"),
                model=self.config.get("model", "qwen/qwen3-coder:free"),
            )
            iterator = iterator_mod.MoltIterator(ollama)
        except Exception as exc:
            errors.append({"stage": "direct_import", "error": str(exc)})
            return self._run_via_molt_class(task, iterations, errors)

        results: List[Dict[str, Any]] = []
        for index in range(1, iterations + 1):
            try:
                self._log(f"molt-v6: running iteration {index}/{iterations}")
                result = iterator.iterate(task, results)
                result.setdefault("iteration", index)
                results.append(result)
                if result.get("error"):
                    errors.append({"stage": "iteration", "iteration": index, "error": result.get("error")})
                    break
            except Exception as exc:
                errors.append(
                    {
                        "stage": "iteration",
                        "iteration": index,
                        "error": str(exc),
                        "traceback": traceback.format_exc(),
                    }
                )
                break
        return results, errors

    def _run_via_molt_class(
        self,
        task: str,
        iterations: int,
        errors: List[Dict[str, Any]],
    ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        try:
            molt_mod = importlib.import_module("molt")
            engine = molt_mod.Molt()
            result = engine.run(task, max_iterations=iterations)
            if isinstance(result, dict):
                result.setdefault("iteration", iterations)
                return [result], errors
            errors.append({"stage": "molt_run", "error": "Molt.run returned a non-dict result"})
        except Exception as exc:
            errors.append(
                {
                    "stage": "molt_run",
                    "error": str(exc),
                    "traceback": traceback.format_exc(),
                }
            )
        return [], errors


def build_report(args: argparse.Namespace) -> Tuple[RunReport, Path]:
    target_path = Path(args.target_file).expanduser().resolve() if args.target_file else None
    target_text = read_text(target_path) if target_path and target_path.exists() else None
    if target_path and target_text is None:
        raise FileNotFoundError(f"Target file does not exist: {target_path}")

    molt_root = Path(args.molt_root).expanduser().resolve()
    config = load_json_file(Path(args.config).expanduser().resolve() if args.config else None)
    task = build_task(args, target_text)
    run_id = f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{slugify(args.name or args.task)}"

    runner = MoltV6Runner(molt_root=molt_root, config=config, quiet=args.quiet)
    raw_results, errors = runner.run_iterations(task, args.iters)

    candidates: List[Candidate] = []
    best_score = float("-inf")
    for raw in raw_results:
        candidate, best_score = candidate_from_result(
            raw,
            best_score=best_score,
            target_path=target_path,
            target_text=target_text,
            min_score=args.min_score,
        )
        candidates.append(candidate)

    accepted = [candidate for candidate in candidates if candidate.accepted]
    status = "accepted" if accepted else "no_accepted_improvements"
    if errors and not raw_results:
        status = "error"

    report = RunReport(
        schema="molt.v6.improvement_assessment.v1",
        created_at=utc_now(),
        task=args.task,
        status=status,
        run_id=run_id,
        molt_root=str(molt_root),
        target_file=str(target_path) if target_path else None,
        target_sha256=stable_hash(target_text) if target_text is not None else None,
        iterations_requested=args.iters,
        accepted_count=len(accepted),
        best_score=max((candidate.score for candidate in candidates), default=0.0),
        candidates=[asdict(candidate) for candidate in candidates],
        errors=errors,
        reviewer_instructions={
            "purpose": "External CLI AI should compare candidate diffs against the target code and decide whether to patch.",
            "preferred_review_steps": [
                "Inspect candidates where accepted is true.",
                "Compare diff and proposed_full_text against target_file and target_sha256.",
                "Run project tests or static checks before applying any change.",
                "Apply only candidates that are correct, minimal, and improve maintainability or behavior.",
            ],
            "diff_field": "candidates[].diff",
            "replacement_field": "candidates[].proposed_full_text",
        },
    )

    output_root = Path(args.output_root).expanduser().resolve()
    output_path = output_root / slugify(args.name or args.task) / run_id / "assessment" / "molt_v6_improvements.json"
    return report, output_path


def parse_args(argv: Optional[Iterable[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Molt v6 headless improvement packager")
    parser.add_argument("--task", required=True, help="Improvement task for Molt/model")
    parser.add_argument("--target-file", help="Target code file the model should improve")
    parser.add_argument("--iters", type=int, default=3, help="Number of recursive iterations")
    parser.add_argument("--min-score", type=float, default=0.0, help="Minimum score for accepted candidates")
    parser.add_argument("--molt-root", default=str(DEFAULT_MOLT_ROOT), help="Existing Molt project root")
    parser.add_argument("--config", help="Optional JSON config overriding model/host")
    parser.add_argument("--output-root", default=str(DEFAULT_OUTPUT_ROOT), help="Root for nested JSON reports")
    parser.add_argument("--name", help="Stable name used in output folder paths")
    parser.add_argument("--include-target", action="store_true", help="Include target code excerpt in the model prompt")
    parser.add_argument("--max-target-chars", type=int, default=24000, help="Max target chars included in prompt")
    parser.add_argument("--quiet", action="store_true", help="Suppress progress logs on stderr")
    return parser.parse_args(argv)


def main(argv: Optional[Iterable[str]] = None) -> int:
    args = parse_args(argv)
    if args.iters < 1:
        print(json.dumps({"error": "--iters must be >= 1"}), file=sys.stdout)
        return 2

    try:
        report, output_path = build_report(args)
        payload = asdict(report)
        atomic_write_json(output_path, payload)
        print(
            json.dumps(
                {
                    "status": report.status,
                    "accepted_count": report.accepted_count,
                    "best_score": report.best_score,
                    "json_path": str(output_path),
                    "run_id": report.run_id,
                },
                sort_keys=True,
            )
        )
        return 0 if report.status != "error" else 1
    except Exception as exc:
        error_payload = {
            "status": "error",
            "error": str(exc),
            "traceback": traceback.format_exc(),
        }
        print(json.dumps(error_payload, sort_keys=True), file=sys.stdout)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
