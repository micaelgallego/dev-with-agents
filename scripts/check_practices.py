#!/usr/bin/env python3
"""Check that each practice has its block and its parts, and that they agree with the index."""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
FIELDS = ["id", "number", "since", "experience", "options", "requires", "related", "ask", "creates"]
PARTS = ["The problem", "What to do", "How to check it", "When not to use it", "What we learned"]


def main() -> int:
    problems = []
    index = (ROOT / "practices/README.md").read_text(encoding="utf-8")
    order = re.findall(r"^\| (\d\.\d+) \| \[`([a-z-]+)`\]\(\2\.md\) \|.*\| (\w+) \|$", index, re.MULTILINE)
    names = [name for _, name, _ in order]
    if len({number for number, _, _ in order}) != len(order):
        problems.append("index: a number is repeated")
    practices = {}
    for path in sorted((ROOT / "practices").glob("*.md")):
        if path.name == "README.md":
            continue
        _, block, text = path.read_text(encoding="utf-8").split("---\n", 2)
        practices[path.stem] = data = yaml.safe_load(block)
        if list(data) != FIELDS:
            problems.append(f"{path.stem}: its fields are {list(data)}, and not {FIELDS}")
            continue
        if data["id"] != path.stem:
            problems.append(f"{path.stem}: its identifier is {data['id']}")
        if f"\n# {data['number']} " not in text:
            problems.append(f"{path.stem}: its title does not start with its number, {data['number']}")
        problems += [f"{path.stem}: without '{part}'" for part in PARTS if f"\n## {part}\n" not in text]
        for option, values in data["options"].items():
            for name in [option, *values]:
                if f"`{name}`" not in text:
                    problems.append(f"{path.stem}: it does not explain the option {name}")
    if sorted(names) != sorted(practices):
        problems.append(f"index: different practices: {set(names) ^ set(practices)}")
    for number, name, experience in order:
        data = practices.get(name, {})
        if data.get("number") != number:
            problems.append(f"index: the number of {name} is not {number}")
        if data.get("experience") != experience.lower():
            problems.append(f"index: the experience of {name} is not {experience}")
        for other in data.get("requires", []):
            if other not in names or names.index(other) > names.index(name):
                problems.append(f"{name}: it requires {other}, that is not before it in the index")
        for other in data.get("related", []):
            if other not in practices:
                problems.append(f"{name}: it is related with {other}, that does not exist")
    titles = re.findall(r"^# .*$", (ROOT / "slides/slides.md").read_text(encoding="utf-8"), re.MULTILINE)
    shown = [number for title in titles for number in re.findall(r'class="n">([\d.]+)<', title)]
    # Several slides can speak of the same practices, so only the first time counts.
    if list(dict.fromkeys(shown)) != [number for number, _, _ in order]:
        problems.append(f"slides: the practices are not all there, or not in order: {list(dict.fromkeys(shown))}")
    print("\n".join(problems) or f"{len(practices)} practices.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
