"""Month-by-month pruning tasks for deciduous vs evergreen bonsai (northern hemisphere)."""
import sys

TASKS = {
    "deciduous": {3: "structural prune before buds open", 6: "cut back to 2 leaf pairs", 9: "light trim only"},
    "evergreen": {4: "pinch candles", 6: "pinch new shoots", 10: "structural prune and wire"},
}


def tasks_for(kind: str, month: int) -> str:
    return TASKS[kind].get(month, "rest: no pruning")


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) > 1 else "deciduous"
    for m in range(1, 13):
        print(f"{m:2d}  {tasks_for(kind, m)}")
