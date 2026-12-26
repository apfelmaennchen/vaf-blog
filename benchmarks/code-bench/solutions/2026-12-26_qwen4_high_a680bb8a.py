"""Split a Markdown document into chunks for a search index."""

from __future__ import annotations

import re
from typing import List, NamedTuple, Tuple

__all__ = ["chunk_markdown"]

_HEADING_RE = re.compile(r"^#{1,6} ")
_LIST_ITEM_RE = re.compile(r"^(?:[-*] |\d+\. )")
_FENCE = "```"


class _Block(NamedTuple):
    """One block of the document: kind plus its raw lines."""

    kind: str
    lines: List[str]


def _tokens(text: str) -> int:
    """Estimated number of tokens in ``text``."""
    return max(1, len(text) // 4)


def _breaks_paragraph(line: str) -> bool:
    """True if this line starts a block other than a paragraph."""
    return (
        bool(_HEADING_RE.match(line))
        or line.startswith(_FENCE)
        or line.startswith("|")
        or bool(_LIST_ITEM_RE.match(line))
    )


def _parse_blocks(text: str) -> List[_Block]:
    """Read the document into its blocks, in order."""
    lines = [raw.rstrip() for raw in text.split("\n")]
    blocks: List[_Block] = []
    index = 0
    count = len(lines)

    while index < count:
        line = lines[index]
        if not line:  # blank line: separates blocks
            index += 1
            continue

        if line.startswith(_FENCE):
            end = count - 1  # unterminated fence runs to the end
            cursor = index + 1
            while cursor < count:
                if lines[cursor].startswith(_FENCE):
                    end = cursor
                    break
                cursor += 1
            blocks.append(_Block("code", lines[index:end + 1]))
            index = end + 1
            continue

        if _HEADING_RE.match(line):
            blocks.append(_Block("heading", [line]))
            index += 1
            continue

        if line.startswith("|"):
            cursor = index
            while cursor < count and lines[cursor].startswith("|"):
                cursor += 1
            blocks.append(_Block("table", lines[index:cursor]))
            index = cursor
            continue

        if _LIST_ITEM_RE.match(line):
            cursor = index
            while cursor < count and lines[cursor] and (
                _LIST_ITEM_RE.match(lines[cursor]) or lines[cursor][:1].isspace()
            ):
                cursor += 1
            blocks.append(_Block("list", lines[index:cursor]))
            index = cursor
            continue

        cursor = index
        while cursor < count and lines[cursor] and not _breaks_paragraph(lines[cursor]):
            cursor += 1
        blocks.append(_Block("paragraph", lines[index:cursor]))
        index = cursor

    return blocks


def _split_lines(lines: List[str], max_tokens: int) -> List[str]:
    """Split a block into pieces at its line breaks."""
    pieces: List[str] = []
    current: List[str] = []
    for line in lines:
        if current and _tokens("\n".join(current + [line])) > max_tokens:
            pieces.append("\n".join(current))
            current = [line]
        else:
            current.append(line)
    if current:
        pieces.append("\n".join(current))
    return pieces


def _split_table(lines: List[str], max_tokens: int) -> List[str]:
    """Split a table into pieces of whole rows, each repeating the header."""
    if not lines:
        return []
    header = lines[0]
    separator = lines[1] if len(lines) >= 2 else None
    head = header if separator is None else header + "\n" + separator
    rows = lines[2:] if separator is not None else lines[1:]

    pieces: List[str] = []
    current: List[str] = []
    for row in rows:
        if current and _tokens(head + "\n" + "\n".join(current + [row])) > max_tokens:
            pieces.append(head + "\n" + "\n".join(current))
            current = [row]
        else:
            current.append(row)
    if current:
        pieces.append(head + "\n" + "\n".join(current))
    if not pieces:
        pieces.append(head)
    return pieces


def _split_block(block: _Block, max_tokens: int) -> List[str]:
    """Split one block into pieces, if it is larger than ``max_tokens``."""
    if block.kind == "table":
        return _split_table(block.lines, max_tokens)
    return _split_lines(block.lines, max_tokens)


def _path_string(stack: List[Tuple[int, str]]) -> str:
    """Join the heading titles of the stack, or ``"Root"`` when empty."""
    return " > ".join(title for _level, title in stack) if stack else "Root"


def chunk_markdown(text: str, max_tokens: int = 260) -> List[dict]:
    """Split a Markdown document into chunks for a search index."""
    blocks = _parse_blocks(text)

    chunks: List[dict] = []
    stack: List[Tuple[int, str]] = []
    pieces: List[str] = []
    path = "Root"
    forced = False  # the next piece joins the current chunk whatever its size

    def flush() -> None:
        nonlocal pieces
        if pieces:
            chunks.append({"content": "\n\n".join(pieces), "header_path": path})
            pieces = []

    for index, block in enumerate(blocks):
        if block.kind == "heading":
            flush()
            line = block.lines[0]
            level = 0
            while line[level] == "#":
                level += 1
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, line[level:].strip()))
            path = _path_string(stack)
            following = blocks[index + 1] if index + 1 < len(blocks) else None
            if following is None or following.kind == "heading":
                continue  # a heading alone is no chunk
            pieces = [line]
            forced = True
            continue

        for piece in _split_block(block, max_tokens):
            if forced:
                pieces.append(piece)
                forced = False
                continue
            if not pieces:
                path = _path_string(stack)
                pieces = [piece]
            elif _tokens("\n\n".join(pieces + [piece])) <= max_tokens:
                pieces.append(piece)
            else:
                flush()
                path = _path_string(stack)
                pieces = [piece]

    flush()
    return chunks


chunk_markdown.__annotations__["return"] = list[dict[str, str]]
