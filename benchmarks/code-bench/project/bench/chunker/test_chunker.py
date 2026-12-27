"""Hidden tests for the chunker task. Plain asserts, no pytest needed:
the flow code_bench runs them with its own small runner; pytest -q
test_chunker.py works too, with the model's chunker.py beside it."""
import re

from chunker import chunk_markdown


def tokens(s):
    return max(1, len(s) // 4)


def para(n, word="word"):
    """A paragraph of about n tokens, on one line."""
    return " ".join([word] * max(1, (n * 4) // (len(word) + 1)))


def contents(chunks):
    return [c["content"] for c in chunks]


# --- form ------------------------------------------------------------------

def test_empty_text_gives_no_chunks():
    assert chunk_markdown("") == []
    assert chunk_markdown("\n\n   \n") == []


def test_the_example():
    assert chunk_markdown("# Contract\n\nIntro text.\n\n## Payment\n\n30 days net.") == [
        {"content": "# Contract\n\nIntro text.", "header_path": "Contract"},
        {"content": "## Payment\n\n30 days net.", "header_path": "Contract > Payment"},
    ]


def test_every_chunk_has_exactly_the_two_keys_as_strings():
    for c in chunk_markdown("Intro.\n\n# A\n\nText.\n\n- one\n- two"):
        assert set(c) == {"content", "header_path"}
        assert isinstance(c["content"], str) and isinstance(c["header_path"], str)
        assert c["content"].strip() == c["content"] != ""


def test_text_before_the_first_heading_is_root():
    chunks = chunk_markdown("Just a note.\n\nAnother line.")
    assert chunks == [{"content": "Just a note.\n\nAnother line.", "header_path": "Root"}]


def test_trailing_whitespace_is_stripped():
    chunks = chunk_markdown("# A   \n\nText with spaces.   \nSecond line.\t")
    assert chunks[0]["content"] == "# A\n\nText with spaces.\nSecond line."


# --- headings and paths -----------------------------------------------------

def test_header_path_replaces_same_and_deeper_levels():
    text = "# A\n\na\n\n## B\n\nb\n\n### C\n\nc\n\n## D\n\nd\n\n# E\n\ne"
    assert [c["header_path"] for c in chunk_markdown(text)] == ["A", "A > B", "A > B > C", "A > D", "E"]


def test_a_heading_starts_a_new_chunk_even_when_both_are_small():
    chunks = chunk_markdown("# A\n\nshort\n\n# B\n\nshort", max_tokens=1000)
    assert contents(chunks) == ["# A\n\nshort", "# B\n\nshort"]


def test_a_heading_alone_is_no_chunk():
    chunks = chunk_markdown("# A\n\n## B\n\nText under B.\n\n## C")
    assert chunks == [{"content": "## B\n\nText under B.", "header_path": "A > B"}]


def test_a_skipped_level_still_builds_the_path():
    chunks = chunk_markdown("# A\n\n### C\n\nText.")
    assert chunks[-1]["header_path"] == "A > C"


def test_a_hash_in_the_title_does_not_change_the_level():
    # Added 2026-12-27 (test set v2): a solution counted every # of the line
    chunks = chunk_markdown("# Lang\n\n## Intro\n\nText.\n\n## C# basics\n\nMore.")
    assert [c["header_path"] for c in chunks] == ["Lang > Intro", "Lang > C# basics"]


def test_a_first_heading_below_level_one_has_no_root_in_its_path():
    # Added 2026-12-27 (test set v2): "Root" only before the first heading
    assert chunk_markdown("## B\n\nText.") == [{"content": "## B\n\nText.", "header_path": "B"}]


def test_after_a_skipped_level_a_sibling_replaces_its_neighbour():
    # Added 2026-12-27 (test set v2): the path is kept by level, not by depth
    chunks = chunk_markdown("# A\n\n### C\n\nc\n\n### E\n\ne")
    assert [c["header_path"] for c in chunks] == ["A > C", "A > E"]


def test_seven_hashes_or_no_space_is_no_heading():
    chunks = chunk_markdown("####### not a heading\n\n#nospace either")
    assert all(c["header_path"] == "Root" for c in chunks)
    assert "####### not a heading" in chunks[0]["content"]


def test_continuation_chunks_do_not_repeat_the_heading():
    text = "# Long\n\n" + "\n\n".join(para(100, f"w{i}") for i in range(5))
    chunks = chunk_markdown(text, max_tokens=260)
    assert len(chunks) >= 2
    assert chunks[0]["content"].startswith("# Long\n\n")
    assert all(not c["content"].startswith("# Long") for c in chunks[1:])
    assert all(c["header_path"] == "Long" for c in chunks)


def test_a_heading_stays_with_a_block_that_does_not_fit_beside_it():
    big = para(300)
    chunks = chunk_markdown("# H\n\n" + big, max_tokens=260)
    assert chunks[0]["content"].startswith("# H\n\n")
    assert all(c["content"] != "# H" for c in chunks)


# --- packing ----------------------------------------------------------------

def test_blocks_are_packed_up_to_the_limit():
    blocks = [para(60, f"p{i}") for i in range(10)]
    chunks = chunk_markdown("\n\n".join(blocks), max_tokens=260)
    assert all(tokens(c) <= 260 for c in contents(chunks))
    # Greedy: a chunk ends only because the next block would not fit
    for a, b in zip(chunks, chunks[1:]):
        first_of_next = b["content"].split("\n\n")[0]
        assert tokens(a["content"] + "\n\n" + first_of_next) > 260


def test_a_paragraph_that_fits_is_never_split():
    blocks = [para(70, f"q{i}") for i in range(8)]
    chunks = chunk_markdown("# T\n\n" + "\n\n".join(blocks), max_tokens=200)
    for b in blocks:
        assert sum(b in c for c in contents(chunks)) == 1


def test_all_text_is_kept_in_order():
    blocks = [para(50, f"x{i}") for i in range(12)]
    text = "# A\n\n" + "\n\n".join(blocks[:6]) + "\n\n## B\n\n" + "\n\n".join(blocks[6:])
    joined = "\n\n".join(contents(chunk_markdown(text, max_tokens=150)))
    positions = [joined.index(b) for b in blocks]
    assert positions == sorted(positions)


# --- code blocks, lists ------------------------------------------------------

def test_a_hash_inside_a_code_block_is_no_heading():
    text = "# Script\n\n```python\n# a comment\nx = 1\n```\n\nAfter."
    chunks = chunk_markdown(text)
    assert [c["header_path"] for c in chunks] == ["Script"]
    assert "```python\n# a comment\nx = 1\n```" in chunks[0]["content"]


def test_a_blank_line_inside_a_code_block_does_not_split_it():
    text = "```\nline one\n\nline three\n```"
    assert contents(chunk_markdown(text)) == [text]


def test_a_list_is_one_block_with_its_indented_lines():
    text = "- one\n  more of one\n- two\n1. three"
    assert contents(chunk_markdown(text)) == [text]


# --- oversized blocks -------------------------------------------------------

def _table(rows, width=40):
    head = "| name | note |\n|---|---|"
    body = "\n".join(f"| row{i} | {'n' * width} |" for i in range(rows))
    return head + "\n" + body


def test_a_large_table_is_split_with_its_header_repeated():
    table = _table(60)
    chunks = chunk_markdown("Before.\n\n" + table + "\n\nAfter.", max_tokens=200)
    pieces = [c for c in contents(chunks) if "| row" in c]
    assert len(pieces) >= 3
    for p in pieces:
        part = p[p.index("| name"):]
        assert part.startswith("| name | note |\n|---|---|\n")
    rows = re.findall(r"\| row(\d+) \|", "\n".join(pieces))
    assert [int(r) for r in rows] == list(range(60))


def test_table_pieces_respect_the_limit():
    chunks = chunk_markdown(_table(80), max_tokens=150)
    assert all(tokens(c) <= 150 for c in contents(chunks))


def test_a_long_block_is_split_at_its_line_breaks():
    lines = [f"line {i} " + "z" * 60 for i in range(40)]
    chunks = chunk_markdown("\n".join(lines), max_tokens=120)
    assert len(chunks) > 1
    assert all(tokens(c) <= 120 for c in contents(chunks))
    rebuilt = "\n".join("\n".join(c.split("\n\n")) for c in contents(chunks)).split("\n")
    assert rebuilt == lines


def test_a_single_overlong_line_stays_whole():
    line = "y" * 3000
    chunks = chunk_markdown("Short.\n\n" + line + "\n\nEnd.", max_tokens=100)
    assert sum(line in c for c in contents(chunks)) == 1


def test_pieces_join_the_text_around_them():
    # A block of four lines (about 140 tokens) over a limit of 120: its
    # pieces (three lines, then one) fill chunks like any other block, so
    # the intro and the outro share chunks with them
    lines = [f"line {i} " + "z" * 133 for i in range(4)]
    text = "Small intro.\n\n" + "\n".join(lines) + "\n\nSmall outro."
    chunks = chunk_markdown(text, max_tokens=120)
    assert contents(chunks) == ["Small intro.\n\n" + "\n".join(lines[:3]), lines[3] + "\n\nSmall outro."]


def test_no_chunk_is_empty_or_a_bare_heading():
    text = "# A\n\n## B\n\n" + "\n\n".join(para(40, f"k{i}") for i in range(6)) + "\n\n# C\n\n# D\n\nend"
    for max_tokens in (50, 120, 260, 1000):
        for c in contents(chunk_markdown(text, max_tokens=max_tokens)):
            assert c.strip()
            assert not re.fullmatch(r"#{1,6} .*", c)


# --- a large document (test set v3, 2026-12-27) ------------------------------

def test_a_large_document_gives_the_expected_chunks():
    """2.9 MB of generated Markdown (big_document.py), compared chunk by
    chunk with the expected header paths and content hashes. Small cases
    missed what this finds: header paths wrong for hundreds of chunks,
    packing that makes three times as many chunks, a crash on real text."""
    import hashlib
    import json
    from pathlib import Path

    from big_document import big_document

    expected = json.loads((Path(__file__).parent / "big_document_expected.json").read_text(encoding="utf-8"))
    doc = big_document()
    assert len(doc) == expected["characters"], "the generated document differs from the one the expectation was made for"
    got = chunk_markdown(doc)
    want = expected["chunks"]
    for i, (chunk, (path, digest)) in enumerate(zip(got, want)):
        assert chunk["header_path"] == path, (
            f"chunk {i} of the large document: header_path {chunk['header_path']!r}, expected {path!r}")
        assert hashlib.sha256(chunk["content"].encode()).hexdigest()[:12] == digest, (
            f"chunk {i} of the large document (header_path {path!r}) has other content than expected; "
            f"it starts {chunk['content'][:80]!r}")
    assert len(got) == len(want), f"the large document gives {len(got)} chunks, expected {len(want)}"
