"""Tests for main.py: the written sentence must pass the gate.

Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters, not
only white space. The judge also needs one sentence with one clear
idea, so the test checks there is exactly one sentence-ending
period and no extra sentence.
"""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import SENTENCE  # noqa: E402


def test_sentence_passes_gate():
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.strip()
    assert SENTENCE.count(".") == 1
    assert "AgentQuest" in SENTENCE
    assert "badge" in SENTENCE.lower()


def test_main_writes_entry_txt(tmp_path):
    out = tmp_path / "entry.txt"
    # main.py writes to /output/entry.txt; run it and read that file.
    subprocess.run([sys.executable, "main.py"], check=True)
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert text == SENTENCE
    assert 1 <= len(text) <= 240


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in tests:
        fn()
        print("PASS", fn.__name__)
    print(f"{len(tests)} tests passed")
