import re


_HEADING_RE = re.compile(r"^(#{1,6}) ")
_LIST_RE = re.compile(r"^(?:[-*] |[0-9]+\. )")


class _Block:
    __slots__ = ("kind", "lines", "level")

    def __init__(self, kind: str, lines: list[str], level: int = 0) -> None:
        self.kind = kind
        self.lines = lines
        self.level = level

    @property
    def text(self) -> str:
        return "\n".join(self.lines)


def _tokens(text: str) -> int:
    return max(1, len(text) // 4)


def _parse_blocks(text: str) -> list[_Block]:
    lines = [line.rstrip() for line in text.splitlines()]
    blocks = []
    i = 0
    count = len(lines)

    while i < count:
        line = lines[i]

        if not line:
            i += 1
            continue

        heading = _HEADING_RE.match(line)
        if heading:
            blocks.append(
                _Block("heading", [line], len(heading.group(1)))
            )
            i += 1
            continue

        if line.startswith("```"):
            start = i
            i += 1
            while i < count and not lines[i].startswith("```"):
                i += 1
            if i < count:
                i += 1
            blocks.append(_Block("code", lines[start:i]))
            continue

        if line.startswith("|"):
            start = i
            i += 1
            while i < count and lines[i].startswith("|"):
                i += 1
            blocks.append(_Block("table", lines[start:i]))
            continue

        if _LIST_RE.match(line):
            start = i
            i += 1
            while i < count and lines[i]:
                next_line = lines[i]
                if _LIST_RE.match(next_line) or next_line[0].isspace():
                    i += 1
                else:
                    break
            blocks.append(_Block("list", lines[start:i]))
            continue

        start = i
        i += 1
        while i < count and lines[i]:
            next_line = lines[i]
            if (
                _HEADING_RE.match(next_line)
                or next_line.startswith("```")
                or next_line.startswith("|")
                or _LIST_RE.match(next_line)
            ):
                break
            i += 1
        blocks.append(_Block("paragraph", lines[start:i]))

    return blocks


def _split_lines(block: _Block, max_tokens: int) -> list[_Block]:
    if not block.lines:
        return [block]

    pieces = []
    current = []
    for line in block.lines:
        candidate = current + [line]
        if current and _tokens("\n".join(candidate)) > max_tokens:
            pieces.append(_Block(block.kind, current, block.level))
            current = [line]
        else:
            current = candidate

    if current:
        pieces.append(_Block(block.kind, current, block.level))
    return pieces


def _split_table(block: _Block, max_tokens: int) -> list[_Block]:
    prefix = block.lines[:2]
    pieces = []
    current = prefix[:]
    has_row = False

    for row in block.lines[2:]:
        candidate = current + [row]
        if has_row and _tokens("\n".join(candidate)) > max_tokens:
            pieces.append(_Block("table", current))
            current = prefix + [row]
        else:
            current = candidate
        has_row = True

    if current:
        pieces.append(_Block("table", current))
    return pieces


def _split_block(block: _Block, max_tokens: int) -> list[_Block]:
    if block.kind == "heading" or _tokens(block.text) <= max_tokens:
        return [block]

    if block.kind == "table":
        if len(block.lines) <= 2:
            return [block]
        return _split_table(block, max_tokens)

    return _split_lines(block, max_tokens)


def _header_path(headers: list[tuple[int, str]]) -> str:
    if not headers:
        return "Root"
    return " > ".join(text for _, text in headers)


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    blocks = _parse_blocks(text)
    chunks = []
    headers = []

    current = []
    current_text = ""
    current_path = "Root"

    def emit() -> None:
        nonlocal current, current_text
        if not current:
            return
        if len(current) == 1 and current[0].kind == "heading":
            current = []
            current_text = ""
            return
        chunks.append(
            {"content": current_text, "header_path": current_path}
        )
        current = []
        current_text = ""

    for block in blocks:
        if block.kind == "heading":
            if current:
                emit()

            level = block.level
            while headers and headers[-1][0] >= level:
                headers.pop()
            headers.append((level, block.text[level + 1 :]))

            current = [block]
            current_text = block.text
            current_path = _header_path(headers)
            continue

        for piece in _split_block(block, max_tokens):
            if (
                current
                and len(current) == 1
                and current[0].kind == "heading"
            ):
                current.append(piece)
                current_text += "\n\n" + piece.text
                continue

            if not current:
                current = [piece]
                current_text = piece.text
                current_path = _header_path(headers)
                continue

            candidate = current_text + "\n\n" + piece.text
            if _tokens(candidate) <= max_tokens:
                current.append(piece)
                current_text = candidate
            else:
                emit()
                current = [piece]
                current_text = piece.text
                current_path = _header_path(headers)

    emit()
    return chunks
