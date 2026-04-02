#!/usr/bin/env python3
"""powerup-kr 진행률 관리 스크립트"""
import sys
import json
import os

PROGRESS_DIR = os.path.expanduser("~/.claude/powerup-kr")
PROGRESS_FILE = os.path.join(PROGRESS_DIR, "progress.json")
TOTAL_LESSONS = 10

DEFAULT_STATE = {"completed": [], "current": 0, "total": TOTAL_LESSONS}


def load():
    try:
        with open(PROGRESS_FILE, "r") as f:
            data = json.load(f)
            if not isinstance(data.get("completed"), list):
                raise ValueError
            data["total"] = TOTAL_LESSONS
            data["completed"] = sorted(set(
                x for x in data["completed"]
                if isinstance(x, int) and 1 <= x <= TOTAL_LESSONS
            ))
            data.setdefault("current", 0)
            return data
    except (FileNotFoundError, json.JSONDecodeError, ValueError, KeyError):
        return DEFAULT_STATE.copy()


def save(data):
    os.makedirs(PROGRESS_DIR, exist_ok=True)
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def main():
    if len(sys.argv) < 2:
        print("Usage: progress.py [load|complete|complete <N>|set-current <N>|reset]", file=sys.stderr)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "load":
        print(json.dumps(load(), ensure_ascii=False))

    elif cmd == "complete":
        data = load()
        lesson = int(sys.argv[2]) if len(sys.argv) > 2 else data.get("current", 0)
        if 1 <= lesson <= TOTAL_LESSONS and lesson not in data["completed"]:
            data["completed"].append(lesson)
            data["completed"] = sorted(data["completed"])
        data["current"] = 0
        save(data)
        print(json.dumps(data, ensure_ascii=False))

    elif cmd == "set-current":
        lesson = int(sys.argv[2])
        data = load()
        data["current"] = lesson
        save(data)
        print(json.dumps(data, ensure_ascii=False))

    elif cmd == "reset":
        save(DEFAULT_STATE.copy())
        print(json.dumps(DEFAULT_STATE, ensure_ascii=False))

    else:
        print(f"Unknown: {cmd}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
