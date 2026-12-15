#!/usr/bin/env python3
"""이메일 초안 다듬기 — 업무 이메일 초안을 정중하고 읽기 쉬운 문장으로 다듬습니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
