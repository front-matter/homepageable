"""Tests for scripts/add_keywords.py. Run them with `make test`."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from add_keywords import keywords_of, with_keywords

NEW = "---\ntags:\n- News\ndoi: 10.1/a\n---\ndoi: text\n"
OLD = "---\ntags:\n- News\nkeywords:\n- Old\n- Older\ndoi: 10.1/a\n---\ndoi: text\n"
DONE = "---\ntags:\n- News\nkeywords:\n- A\n- B, C\ndoi: 10.1/a\n---\ndoi: text\n"


def test_keywords_of() -> None:
    """Subfields come before topics; fields and tags are left out."""
    subjects = [
        {"id": "https://openalex.org/fields/17", "subject": "F", "scheme": "Fields"},
        {"id": "https://openalex.org/T1", "subject": "T", "scheme": "Topics"},
        {
            "id": "https://openalex.org/subfields/2",
            "subject": "S",
            "scheme": "Subfields",
        },
        {"subject": "News"},
    ]
    assert list(keywords_of({"metadata": {"subjects": subjects}}).items()) == [
        ("S", "https://openalex.org/subfields/2"),
        ("T", "https://openalex.org/T1"),
    ]


@pytest.mark.parametrize(
    ("text", "replace", "expected"),
    [
        pytest.param(NEW, True, DONE, id="added"),
        pytest.param(NEW, False, DONE, id="added without topic"),
        pytest.param(OLD, True, DONE, id="replaced"),
        pytest.param(OLD, False, OLD, id="kept"),
        pytest.param(DONE, True, DONE, id="unchanged"),
    ],
)
def test_with_keywords(text: str, replace: bool, expected: str) -> None:
    """The keywords are above the DOI, once."""
    assert with_keywords(text, ["A", "B, C"], replace=replace) == expected


def test_with_keywords_quotes_yaml() -> None:
    """A name that YAML would read as something else is quoted."""
    assert '- "A: b"\n' in with_keywords(NEW, ["A: b"])
