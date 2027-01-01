"""Tests for scripts/add_openalex_tags.py. Run them with `make test`."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from add_openalex_tags import BLOG_SUBFIELD, openalex_tags, with_tags

KNOWN = {"A", "B, C", "Old"}


def subject(scheme: str, name: str) -> dict[str, str]:
    """Return a subject of a record."""
    return {"id": f"https://openalex.org/{name}", "subject": name, "scheme": scheme}


def post(tags: str) -> str:
    """Return a post with these lines of front matter."""
    return f"---\ntitle: A\n{tags}doi: 10.1/a\n---\ntags: text\n"


@pytest.mark.parametrize(
    ("subjects", "expected"),
    [
        pytest.param([("Subfields", "S")], ["S"], id="no topic"),
        pytest.param([("Topics", "T"), ("Subfields", "S")], ["T"], id="same subfield"),
        pytest.param(
            [("Subfields", "S"), ("Subfields", "S2"), ("Topics", "T")],
            ["S", "T"],
            id="other subfield",
        ),
        pytest.param([("Fields", "F")], [], id="neither"),
        pytest.param([("Subfields", BLOG_SUBFIELD)], [], id="blog"),
        pytest.param(
            [("Subfields", BLOG_SUBFIELD), ("Subfields", "S"), ("Topics", "T")],
            ["T"],
            id="blog and topic",
        ),
    ],
)
def test_openalex_tags(subjects: list[tuple[str, str]], expected: list[str]) -> None:
    """Subfields come before the topic, without that of the topic."""
    record = {"metadata": {"subjects": [{"subject": "News"}]}}
    record["metadata"]["subjects"] += [subject(*s) for s in subjects]
    assert openalex_tags(record) == {n: f"https://openalex.org/{n}" for n in expected}


DONE = post("tags:\n- News\n- A\n- B, C\n")


@pytest.mark.parametrize(
    ("tags", "replace", "expected"),
    [
        pytest.param("tags:\n- News\n", True, DONE, id="added"),
        pytest.param("tags:\n- News\n", False, DONE, id="added without topic"),
        pytest.param("tags: [News]\n", True, DONE, id="inline list"),
        pytest.param("tags:\n- News\n- Old\n", True, DONE, id="replaced"),
        pytest.param("tags: [News, Old]\n", False, None, id="kept"),
        pytest.param("tags:\n- News\n- A\n- B, C\n", True, DONE, id="unchanged"),
        pytest.param("", True, post("tags:\n- A\n- B, C\n"), id="no tags"),
        pytest.param("tags: []\n", True, post("tags:\n- A\n- B, C\n"), id="empty"),
    ],
)
def test_with_tags(tags: str, replace: bool, expected: str | None) -> None:
    """The OpenAlex tags are after the post's own, once."""
    text = post(tags)
    assert with_tags(text, ["A", "B, C"], KNOWN, replace=replace) == (expected or text)


def test_with_tags_quotes_yaml() -> None:
    """A name that YAML would read as something else is quoted."""
    assert '- "A: b"\n' in with_tags(post(""), ["A: b"], KNOWN)
