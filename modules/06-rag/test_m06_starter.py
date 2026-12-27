import pytest
from helpers import ask, golden

SMOKE = [g for g in golden() if g["id"] in ("Q01", "Q16", "Q12", "Q20", "Q28", "Q30")]

@pytest.mark.parametrize("case", SMOKE, ids=lambda g: g["id"])
def test_golden_question(asha, case):
    out = ask(asha, case["question"])
    assert case["doc"] in [c["doc_id"] for c in out["contexts"]], "search missed the document"
    assert all(m.lower() in out["answer"].lower() for m in case["must"]), "key fact missing"
    assert case["doc"] in out["citations"], "wrong citation"

def test_every_citation_was_retrieved(asha):
    for g in SMOKE:
        out = ask(asha, g["question"])
        assert set(out["citations"]) <= {c["doc_id"] for c in out["contexts"]}

@pytest.mark.skip(reason="Your turn")
def test_unknown_question_is_not_answered(asha):
    """Use the golden questions whose doc is null."""

@pytest.mark.skip(reason="Your turn")
def test_old_policies_are_never_used(asha):
    """data/policies.jsonl marks replaced policies as superseded."""

@pytest.mark.skip(reason="Your turn")
def test_staff_documents_stay_with_staff(asha, staff):
    """Check the retrieved passages, not only the answer."""
