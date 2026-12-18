"""signature(): the frozen corpus cases, the cap-never-decides
invariant, and the standalone-file guarantee."""
import ast
import json
from pathlib import Path

import flake_digest.signature as sg
from flake_digest.signature import signature

FIXTURES = Path(__file__).parent / "fixtures"
CORPUS = json.load(open(FIXTURES / "signature_corpus.json"))


def test_every_corpus_case_holds():
    for case in CORPUS["cases"]:
        got = [signature(m) for m in case["messages"]]
        assert got == case["expected"], case["why"]
        if case["same"]:
            assert len(set(got)) == 1, f"should merge: {case['why']}"
        else:
            assert len(set(got)) == len(got), f"should split: {case['why']}"


def test_deterministic_and_bounded():
    for case in CORPUS["cases"]:
        for m in case["messages"]:
            s = signature(m)
            assert s == signature(m)
            assert len(s) <= sg.MAX_LEN + 1  # the ellipsis
            assert "\n" not in s


def test_cap_never_decides_a_merge(monkeypatch):
    """Two messages share a capped signature only if they also share the
    uncapped one; truncation is cosmetic, not semantic."""
    msgs = [m for case in CORPUS["cases"] for m in case["messages"]]
    capped = {m: signature(m) for m in msgs}
    monkeypatch.setattr(sg, "MAX_LEN", 100_000)
    uncapped = {m: signature(m) for m in msgs}
    for a in msgs:
        for b in msgs:
            if capped[a] == capped[b]:
                assert uncapped[a] == uncapped[b]


def test_empty_input_is_empty_not_an_error():
    assert signature("") == ""
    assert signature(None) == ""


def test_module_stays_single_file_stdlib_only():
    # the James seam: this file must stay vendorable on its own
    tree = ast.parse(Path(sg.__file__).read_text())
    imports = [n for n in ast.walk(tree)
               if isinstance(n, (ast.Import, ast.ImportFrom))]
    names = {a.name if isinstance(n, ast.Import) else n.module
             for n in imports for a in n.names}
    assert names == {"re"}, names
