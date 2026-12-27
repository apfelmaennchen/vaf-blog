import re


def _tokens(s: str) -> int:
    return max(1, len(s) // 4)


_HEADING_RE = re.compile(r"^(#{1,6}) (.*)$")
_LIST_ITEM_RE = re.compile(r"^(?:[-*] |\d+\. )")


def _is_heading(line: str):
    m = _HEADING_RE.match(line)
    if not m:
        return None
    return len(m.group(1)), m.group(2).strip()


def _is_list_item(line: str) -> bool:
    return bool(_LIST_ITEM_RE.match(line))


def _is_indented(line: str) -> bool:
    return bool(line) and (line[0] == " " or line[0] == "\t")


def _parse_blocks(text: str):
    """Return list of (kind, lines) in order."""
    raw_lines = text.splitlines()
    lines = [ln.rstrip() for ln in raw_lines]
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.strip() == "":
            i += 1
            continue

        # Heading
        if _is_heading(line) is not None:
            blocks.append(("heading", [line]))
            i += 1
            continue

        # Code block
        if line.startswith("```"):
            j = i + 1
            while j < n and not lines[j].startswith("```"):
                j += 1
            if j < n:
                j += 1  # include closing fence
            blocks.append(("code", lines[i:j]))
            i = j
            continue

        # Table
        if line.startswith("|"):
            j = i
            while j < n and lines[j].startswith("|"):
                j += 1
            blocks.append(("table", lines[i:j]))
            i = j
            continue

        # List
        if _is_list_item(line):
            j = i
            while j < n:
                if _is_list_item(lines[j]) or _is_indented(lines[j]):
                    j += 1
                else:
                    break
            blocks.append(("list", lines[i:j]))
            i = j
            continue

        # Paragraph
        j = i
        while j < n:
            cur = lines[j]
            if cur.strip() == "":
                break
            if _is_heading(cur) is not None:
                break
            if cur.startswith("```"):
                break
            if cur.startswith("|"):
                break
            if _is_list_item(cur):
                break
            j += 1
        blocks.append(("paragraph", lines[i:j]))
        i = j
    return blocks


def _split_lines_greedily(lines, max_tokens):
    pieces = []
    current = []
    for line in lines:
        if not current:
            current = [line]
        else:
            candidate = "\n".join(current + [line])
            if _tokens(candidate) <= max_tokens:
                current.append(line)
            else:
                pieces.append("\n".join(current))
                current = [line]
    if current:
        pieces.append("\n".join(current))
    return pieces


def _split_table(lines, max_tokens):
    if len(lines) <= 2:
        # Header (and possibly separator) alone: nothing to split.
        return ["\n".join(lines)]
    header = lines[0]
    separator = lines[1]
    rows = lines[2:]
    pieces = []
    current = [header, separator]
    for row in rows:
        candidate = "\n".join(current + [row])
        if _tokens(candidate) <= max_tokens:
            current.append(row)
        elif len(current) == 2:
            # A single row does not fit even with header/separator:
            # keep it as its own piece where possible.
            current.append(row)
            pieces.append("\n".join(current))
            current = [header, separator]
        else:
            pieces.append("\n".join(current))
            current = [header, separator, row]
    if current and len(current) > 2:
        pieces.append("\n".join(current))
    if not pieces:
        # No data rows were added (should not happen), return whole table.
        return ["\n".join(lines)]
    return pieces


def _split_block(kind, lines, max_tokens):
    text = "\n".join(lines)
    if _tokens(text) <= max_tokens:
        return [text]
    if kind == "table":
        return _split_table(lines, max_tokens)
    if kind == "heading":
        return [text]
    return _split_lines_greedily(lines, max_tokens)


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    if max_tokens < 1:
        max_tokens = 1

    blocks = _parse_blocks(text)

    # Expand blocks into pieces, preserving heading information.
    # Each piece: (is_heading, level, title, text)
    pieces = []
    for kind, lines in blocks:
        if kind == "heading":
            level, title = _is_heading(lines[0])
            for piece_text in _split_block(kind, lines, max_tokens):
                pieces.append((True, level, title, piece_text))
        else:
            for piece_text in _split_block(kind, lines, max_tokens):
                pieces.append((False, None, None, piece_text))

    chunks: list[dict[str, str]] = []
    stack: list[tuple[int, str]] = []  # (level, title)

    current: list[str] = []
    current_path = "Root"
    current_is_heading_only = False

    def flush():
        nonlocal current, current_path, current_is_heading_only
        if current:
            if not (len(current) == 1 and current_is_heading_only):
                chunks.append(
                    {"content": "\n\n".join(current), "header_path": current_path}
                )
        current = []
        current_path = _path_from_stack(stack)
        current_is_heading_only = False

    def _path_from_stack(st):
        if not st:
            return "Root"
        return " > ".join(title for _, title in st)

    for is_heading, level, title, piece_text in pieces:
        if is_heading:
            # A heading always starts a new chunk (discarding a
            # heading-only predecessor).
            if current:
                flush()
            # Update path.
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, title))
            current = [piece_text]
            current_path = _path_from_stack(stack)
            current_is_heading_only = True
            continue

        if not current:
            current = [piece_text]
            current_path = _path_from_stack(stack)
            current_is_heading_only = False
        elif current_is_heading_only:
            # Force the first block after a heading into its chunk.
            current.append(piece_text)
            current_is_heading_only = False
        else:
            candidate = "\n\n".join(current + [piece_text])
            if _tokens(candidate) <= max_tokens:
                current.append(piece_text)
            else:
                flush()
                current = [piece_text]
                current_path = _path_from_stack(stack)
                current_is_heading_only = False

    if current:
        flush()

    return chunks
