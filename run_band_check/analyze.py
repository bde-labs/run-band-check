import json
from typing import Dict, List, NamedTuple, Set
from .load import Run


class TaskResult(NamedTuple):
    task_id: str
    verdict: str
    k: int
    n: int
    infra: int
    differing: List[str]


def _differing_keys(valid: List[Run]) -> List[str]:
    n = len(valid)
    if n < 2:
        return []
    first_values = {}  # type: Dict[str, str]
    present_counts = {}  # type: Dict[str, int]
    differing = set()  # type: Set[str]
    for run in valid:
        for key, value in run.config.items():
            if key in differing:
                continue
            present_counts[key] = present_counts.get(key, 0) + 1
            encoded = json.dumps(value, sort_keys=True, separators=(",", ":"))
            if key not in first_values:
                first_values[key] = encoded
            elif first_values[key] != encoded:
                differing.add(key)
    for key, count in present_counts.items():
        if count < n:
            differing.add(key)
    return sorted(differing)


def analyze(runs: List[Run], min_runs: int) -> List[TaskResult]:
    groups = {}  # type: Dict[str, List[Run]]
    for run in runs:
        groups.setdefault(run.task_id, []).append(run)
    results = []  # type: List[TaskResult]
    for task_id in sorted(groups):
        group = groups[task_id]
        valid = [run for run in group if run.termination == "completed" and run.tool_calls != 0]
        n = len(valid)
        k = sum(run.passed for run in valid)
        differing = _differing_keys(valid)
        if differing:
            verdict = "mixed-config"
        elif 0 < k < n:
            verdict = "varied"
        elif n < min_runs:
            verdict = "insufficient-runs"
        elif k == n:
            verdict = "stable-pass"
        else:
            verdict = "stable-fail"
        results.append(TaskResult(task_id, verdict, k, n, len(group) - n, differing))
    return results
