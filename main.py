import json
from datetime import datetime, timezone


def health_check() -> dict:
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    print(json.dumps(health_check(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
