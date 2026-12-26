import re


def _tokens(s: str) -> int:
    return max(1, len(s) // 4)


def _is_heading(line: str):
    m = re.match(r"^(#{1,6}) ", line)
    if not m:
        return None
    return len(m.group(1)), line[len(m.group(1)) + 1:].strip()


def _is_list_item(line: str) -> bool:
    if line.startswith("- ") or line.startswith("* "):
        return True
    return re.match(r"^\d+\. ", line) is not None


def _is_fence(line: str) -> bool:
    return line.startswith("```")


def _parse_blocks(text: str):
    # Strip trailing whitespace from each line.
    raw_lines = [ln.rstrip() for ln in text.splitlines()]
    blocks = []  # list of dicts: kind, text, level, title
    i = 0
    n = len(raw_lines)
    while i < n:
        line = raw_lines[i]
        if line.strip() == "":
            i += 1
            continue

        heading = _is_heading(line)
        if heading is not None:
            level, title = heading
            blocks.append(
                {"kind": "heading", "text": line, "level": level, "title": title}
            )
            i += 1
            continue

        if _is_fence(line):
            start = i
            i += 1
            while i < n and not _is_fence(raw_lines[i]):
                i += 1
            if i < n:  # include closing fence
                i += 1
            blocks.append(
                {"kind": "code", "text": "\n".join(raw_lines[start:i])}
            )
            continue

        if line.startswith("|"):
            start = i
            while i < n and raw_lines[i].strip() != "" and raw_lines[i].startswith("|"):
                i += 1
            blocks.append(
                {"kind": "table", "text": "\n".join(raw_lines[start:i])}
            )
            continue

        if _is_list_item(line):
            start = i
            while i < n and raw_lines[i].strip() != "":
                cur = raw_lines[i]
                if _is_list_item(cur):
                    i += 1
                    continue
                # Indented continuation under a list item.
                if cur[:1] in (" ", "\t"):
                    i += 1
                    continue
                break
            blocks.append(
                {"kind": "list", "text": "\n".join(raw_lines[start:i])}
            )
            continue

        # Paragraph: consecutive other non-empty lines.
        start = i
        while i < n and raw_lines[i].strip() != "":
            cur = raw_lines[i]
            if (
                _is_heading(cur) is not None
                or _is_fence(cur)
                or cur.startswith("|")
                or _is_list_item(cur)
            ):
                break
            i += 1
        blocks.append(
            {"kind": "paragraph", "text": "\n".join(raw_lines[start:i])}
        )

    return blocks


def _split_table(text: str, max_tokens: int):
    lines = text.split("\n")
    if len(lines) < 3:
        return [text]
    header = lines[0]
    separator = lines[1]
    rows = lines[2:]
    pieces = []
    current = [header, separator]
    for row in rows:
        candidate = current + [row]
        if _tokens("\n".join(candidate)) <= max_tokens:
            current = candidate
        else:
            # Flush current only if it has a row; if current is just
            # header+separator (should not happen because first row is
            # always added below), avoid emitting an empty piece.
            if len(current) > 2:
                pieces.append("\n".join(current))
            current = [header, separator, row]
    if len(current) > 2:
        pieces.append("\n".join(current))
    elif not pieces:
        # No rows were added (e.g. no rows), return original.
        return [text]
    return pieces


def _split_by_lines(text: str, max_tokens: int):
    lines = text.split("\n")
    pieces = []
    current = []
    for line in lines:
        if not current:
            current = [line]
            continue
        candidate = current + [line]
        if _tokens("\n".join(candidate)) <= max_tokens:
            current = candidate
        else:
            pieces.append("\n".join(current))
            current = [line]
    if current:
        pieces.append("\n".join(current))
    return pieces


def _split_blocks(blocks, max_tokens: int):
    units = []  # dicts: kind, text, level, title
    for block in blocks:
        if _tokens(block["text"]) <= max_tokens:
            units.append(dict(block))
            continue
        if block["kind"] == "table":
            for piece in _split_table(block["text"], max_tokens):
                units.append({"kind": "table", "text": piece})
        elif block["kind"] == "heading":
            # A heading is a single line; splitting by lines keeps it
            # as one piece.
            for piece in _split_by_lines(block["text"], max_tokens):
                units.append(
                    {
                        "kind": "heading",
                        "text": piece,
                        "level": block["level"],
                        "title": block["title"],
                    }
                )
        else:
            for piece in _split_by_lines(block["text"], max_tokens):
                units.append({"kind": block["kind"], "text": piece})
    return units


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    if not text.strip():
        return []

    blocks = _parse_blocks(text)
    if not blocks:
        return []

    units = _split_blocks(blocks, max_tokens)

    chunks: list[dict[str, str]] = []
    stack: list[tuple[int, str]] = []  # (level, title)

    current_texts: list[str] = []
    current_is_heading_only = False
    current_header_path = "Root"

    def _flush():
        nonlocal current_texts, current_is_heading_only
        if not current_texts:
            return
        # A heading alone produces no chunk.
        if len(current_texts) == 1 and current_is_heading_only:
            current_texts = []
            current_is_heading_only = False
            return
        chunks.append(
            {
                "content": "\n\n".join(current_texts),
                "header_path": current_header_path,
            }
        )
        current_texts = []
        current_is_heading_only = False

    def _current_path() -> str:
        if not stack:
            return "Root"
        return " > ".join(title for _, title in stack)

    for unit in units:
        if unit["kind"] == "heading":
            # Heading always starts a new chunk.
            _flush()
            level = unit["level"]
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, unit["title"]))
            current_header_path = _current_path()
            current_texts = [unit["text"]]
            current_is_heading_only = True
            continue

        # Non-heading unit.
        if not current_texts:
            current_header_path = _current_path()
            current_texts = [unit["text"]]
            current_is_heading_only = False
        elif current_is_heading_only:
            # First block after a heading is held with the heading,
            # even if over the limit.
            current_texts.append(unit["text"])
            current_is_heading_only = False
        else:
            candidate = "\n\n".join(current_texts + [unit["text"]])
            if _tokens(candidate) <= max_tokens:
                current_texts.append(unit["text"])
            else:
                _flush()
                current_header_path = _current_path()
                current_texts = [unit["text"]]
                current_is_heading_only = False

    _flush()
    return chunks
