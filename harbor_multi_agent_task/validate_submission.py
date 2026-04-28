import json
from pathlib import Path

ROOT = Path(__file__).parent


def load_json(path: str):
    with open(ROOT / path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_required_files() -> list[str]:
    required = [
        "task.yaml",
        "README.md",
        "requirements.txt",
        "artifacts/app/main.py",
        "artifacts/app/models.py",
        "artifacts/app/store.py",
        "artifacts/app/auth.py",
        "artifacts/app/tests/test_orders.py",
        "oracle/expected_findings.json",
        "oracle/scoring_rubric.json",
        "logs/single_agent_run.md",
        "logs/multi_agent_run.md",
        "solutions/multi_agent/final_aggregated_output.json",
    ]
    missing = [p for p in required if not (ROOT / p).exists()]
    return missing


def main() -> int:
    missing = validate_required_files()
    if missing:
        print("FAIL: Missing files")
        for item in missing:
            print(f"- {item}")
        return 1

    oracle = load_json("oracle/expected_findings.json")
    result = load_json("solutions/multi_agent/final_aggregated_output.json")

    single_score = result["single_agent_score"]
    multi_score = result["multi_agent_score"]
    gap = result["performance_gap"]
    required_gap = oracle["minimum_required_gap"]

    expected_ids = {item["id"] for item in oracle["must_find"]}
    found_ids = set(result["oracle_findings_met"])

    print(f"Single-agent score: {single_score}/100")
    print(f"Multi-agent score: {multi_score}/100")
    print(f"Performance gap: {gap} points")

    if not expected_ids.issubset(found_ids):
        print("FAIL: Not all oracle findings are met")
        print("Missing:", sorted(expected_ids - found_ids))
        return 1

    if multi_score < oracle["minimum_multi_agent_score"]:
        print("FAIL: Multi-agent score below threshold")
        return 1

    if gap < required_gap:
        print("FAIL: Performance gap below required threshold")
        return 1

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
