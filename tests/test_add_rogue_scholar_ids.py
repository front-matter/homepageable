"""Tests for scripts/add_rogue_scholar_ids.py. Run them with `make test`."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from add_rogue_scholar_ids import with_record_id

IDS = {"10.53731/abcde-12345": "hzmvn-whg96"}
DONE = (
    "---\ndoi: 10.53731/abcde-12345\nrogueScholarId: hzmvn-whg96\ndraft: true\n---\nA\n"
)
OTHER = "---\ndoi: 10.53731/new\n---\nA\n"
IN_TEXT = "---\ntitle: A\n---\n---\ndoi: 10.53731/abcde-12345\n---\n"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        pytest.param(
            "---\ndoi: 10.53731/abcde-12345\ndraft: true\n---\nA\n", DONE, id="added"
        ),
        pytest.param(DONE, DONE, id="kept"),
        pytest.param(DONE.replace("hzmvn", "other"), DONE, id="replaced"),
        pytest.param(OTHER, OTHER, id="not archived"),
        pytest.param(IN_TEXT, IN_TEXT, id="DOI in the text"),
        pytest.param("no front matter", "no front matter", id="no front matter"),
    ],
)
def test_with_record_id(text: str, expected: str) -> None:
    """The ID is added below the DOI, once."""
    assert with_record_id(text, IDS) == expected
