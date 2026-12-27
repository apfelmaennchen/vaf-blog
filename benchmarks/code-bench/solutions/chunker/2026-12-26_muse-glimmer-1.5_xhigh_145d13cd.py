import re

__all__ = ["chunk_markdown"]

_ORDERED_LIST_RE = re.compile(r"^\d+\. ")


def _tokens(s: str) -> int:
    return max(1, len(s) // 4)


def _parse_heading(line: str):
    count = 0
    while count < len(line) and line[count] == "#":
        count += 1
    if 1 <= count <= 6 and count < len(line) and line[count] == " ":
        return count, line[count:].strip()
    return None


def _is_list_marker(line: str) -> bool:
    return (
        line.startswith("- ")
        or line.startswith("* ")
        or _ORDERED_LIST_RE.match(line) is not None
    )


def _split_at_line_breaks(lines: list[str], max_tokens: int) -> list[str]:
    pieces = []
    current: list[str] = []
    for line in lines:
        if not current:
            current = [line]
        elif _tokens("\n".join(current + [line])) <= max_tokens:
            current.append(line)
        else:
            pieces.append("\n".join(current))
            current = [line]
    if current:
        pieces.append("\n".join(current))
    return pieces


def _split_table(lines: list[str], max_tokens: int) -> list[str]:
    if len(lines) < 2:
        return ["\n".join(lines)]

    header, separator = lines[0], lines[1]
    rows = lines[2:]
    if not rows:
        return ["\n".join(lines)]

    pieces = []
    current = [header, separator]
    for row in rows:
        if len(current) == 2:
            current.append(row)
        elif _tokens("\n".join(current + [row])) <= max_tokens:
            current.append(row)
        else:
            pieces.append("\n".join(current))
            current = [header, separator, row]
    pieces.append("\n".join(current))
    return pieces


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    if not text:
        return []

    lines = [line.rstrip() for line in text.splitlines()]
    blocks: list[tuple[str, list[str]]] = []

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]

        if line == "":
            i += 1
            continue

        if line.startswith("```"):
            start = i
            i += 1
            while i < n and not lines[i].startswith("```"):
                i += 1
            if i < n:
                i += 1
            blocks.append(("code", lines[start:i]))
            continue

        if _parse_heading(line) is not None:
            blocks.append(("heading", [line]))
            i += 1
            continue

        if line.startswith("|"):
            start = i
            i += 1
            while i < n and lines[i].startswith("|"):
                i += 1
            blocks.append(("table", lines[start:i]))
            continue

        if _is_list_marker(line):
            start = i
            i += 1
            while (
                i < n
                and lines[i] != ""
                and (_is_list_marker(lines[i]) or lines[i][0] in " \t")
            ):
                i += 1
            blocks.append(("list", lines[start:i]))
            continue

        start = i
        i += 1
        while (
            i < n
            and lines[i] != ""
            and _parse_heading(lines[i]) is None
            and not lines[i].startswith("```")
            and not lines[i].startswith("|")
            and not _is_list_marker(lines[i])
        ):
            i += 1
        blocks.append(("paragraph", lines[start:i]))

    pieces: list[tuple[str, bool, int | None, str | None]] = []
    for kind, block_lines in blocks:
        if kind == "heading":
            level, title = _parse_heading(block_lines[0])
            pieces.append(("\n".join(block_lines), True, level, title))
            continue

        block_text = "\n".join(block_lines)
        if _tokens(block_text) <= max_tokens:
            pieces.append((block_text, False, None, None))
        elif kind == "table":
            for piece_text in _split_table(block_lines, max_tokens):
                pieces.append((piece_text, False, None, None))
        else:
            for piece_text in _split_at_line_breaks(block_lines, max_tokens):
                pieces.append((piece_text, False, None, None))

    chunks: list[dict[str, str]] = []
    header_stack: list[tuple[int, str]] = []
    current_pieces: list[tuple[str, bool]] = []
    current_path = "Root"
    current_is_heading_only = False

    def _flush() -> None:
        nonlocal current_pieces, current_is_heading_only
        if current_pieces and not current_is_heading_only:
            chunks.append(
                {
                    "content": "\n\n".join(
                        piece_text for piece_text, _ in current_pieces
                    ),
                    "header_path": current_path,
                }
            )
        current_pieces = []
        current_is_heading_only = False

    for piece_text, is_heading, level, title in pieces:
        if is_heading:
            _flush()
            header_stack = [(lvl, t) for lvl, t in header_stack if lvl < level] + [
                (level, title)
            ]
            current_pieces = [(piece_text, True)]
            current_path = " > ".join(t for _, t in header_stack)
            current_is_heading_only = True
        elif not current_pieces:
            current_pieces = [(piece_text, False)]
            current_path = (
                " > ".join(t for _, t in header_stack) if header_stack else "Root"
            )
            current_is_heading_only = False
        elif current_is_heading_only:
            current_pieces.append((piece_text, False))
            current_is_heading_only = False
        else:
            candidate = "\n\n".join(
                [piece for piece, _ in current_pieces] + [piece_text]
            )
            if _tokens(candidate) <= max_tokens:
                current_pieces.append((piece_text, False))
            else:
                _flush()
                current_pieces = [(piece_text, False)]
                current_path = (
                    " > ".join(t for _, t in header_stack) if header_stack else "Root"
                )
                current_is_heading_only = False

    _flush()
    return chunks
