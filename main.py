#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

make.fun entry for competition u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.
The program reads its own repository, measures it honestly, and delivers
the worst sentence a reviewer can write about it, computed from the real
numbers. The sentence is deterministic: the same repository always gets
the same sentence.
Writes the one-liner to /output/entry.txt and prints it.
The sentence is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs and tests."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    longest = 0
    longest_line = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        longest = max(longest, len(text.splitlines()))
        longest_line = max(longest_line, max((len(l) for l in text.splitlines()), default=0))
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "longest": longest,
        "longest_line": longest_line,
    }


def worst_sentence(stats: dict) -> str:
    """One line: the worst sentence a reviewer can write about this repo."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    test_word = "test" if tests == 1 else "tests"
    return (
        f"LGTM — this {files}-Python-{file_word}, {lines}-line change "
        f"carries {todos} {todo_word}, {tests} {test_word} and a "
        f"{stats['longest_line']}-character line, and its longest file "
        f"alone runs {stats['longest']} lines, so whoever merges it is "
        f"not approving code, they are scheduling the next outage."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = worst_sentence(measure(root))
    assert line.count("\n") == 0, "the sentence must be exactly one line"
    assert len(line) > 40, "the sentence is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
