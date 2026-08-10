"""ENDEMPTS Configuration - Token budgets, persistence, constraints"""

TOKEN_CONFIG = {
    "soft_limit": 50000,
    "hard_limit": 100000,
}

PERSISTENCE = {
    "hive_db": "endempts/data/hive.db",
}

CONSTITUTION = {
    "max_self_modifications_per_cycle": 3,
    "max_clones_per_agent": 5,
}
