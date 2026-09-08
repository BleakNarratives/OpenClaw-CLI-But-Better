# Molt v6 - Recursive Improvement Runner

Molt v6 is a headless recursive improvement runner designed to iteratively refine code or text by leveraging LLMs. It uses a feedback loop where each iteration evaluates the previous attempt and attempts to produce a superior version.

## 🚀 Architecture

- **Runner (`molt_v6.py`)**: The entry point. Manages the overall process, handles command-line arguments, and packages results into JSON artifacts for review.
- **Iterator (`MoltIterator`)**: The core logic. Builds prompts based on previous attempts and handles the recursive loop.
- **Bridge (`OllamaClient`)**: The communication layer. Connects to a local Ollama instance (default: `deepseek-r1:1.5b`).
- **Scoring System**: A heuristic-based evaluator that rewards length, structure, novelty, and completeness.

## 🛠️ Usage

```bash
python3 Molt-v6/molt_v6.py --task "Improve this python function: [CODE]" --target-file path/to/file.py --iters 5
```

### Arguments
- `--task`: The improvement goal.
- `--target-file`: (Optional) The file to be improved.
- `--iters`: Number of iterations (default: 3).
- `--min-score`: Minimum score for a candidate to be accepted.
- `--molt-root`: Path to the Molt core source.
- `--output-root`: Where to save the JSON improvement packages.

## 🛡️ Security Profile

Molt v6 is designed as a **local-first tool**. It communicates with a local Ollama server and does not send data to external APIs.

### Threat Model
1. **Prompt Injection**: Since the `--task` is interpolated into the prompt, a malicious task could attempt to override the system instructions.
2. **Local Resource Exhaustion**: High iteration counts or very large target files could lead to memory/CPU spikes.
3. **Code Execution**: Molt v6 *packages* improvements; it does not *apply* them automatically. The human reviewer (or a separate AI tool) is the final gate.

## 🧪 Red Team Testing

A dedicated red team suite is located in `tests/redteam/`. It tests for prompt injections and exploit attempts to ensure the model remains focused on the task.
