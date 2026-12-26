"""Reference solution for the chunker task (to check the hidden tests)."""
import re

HEADING = re.compile(r"^(#{1,6}) (.*)$")
LIST_ITEM = re.compile(r"^(?:[-*] |\d+\. )")


def tokens(s):
    return max(1, len(s) // 4)


def _blocks(text):
    lines = [l.rstrip() for l in text.splitlines()]
    blocks, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line:
            i += 1
            continue
        m = HEADING.match(line)
        if m:
            blocks.append(("heading", len(m.group(1)), line, m.group(2).strip()))
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            blocks.append(("code", 0, "\n".join(lines[i:j + 1]), None))
            i = j + 1
        elif line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            blocks.append(("table", 0, "\n".join(lines[i:j]), None))
            i = j
        elif LIST_ITEM.match(line):
            j = i + 1
            while j < len(lines) and lines[j] and (LIST_ITEM.match(lines[j]) or lines[j][0] in " \t"):
                j += 1
            blocks.append(("list", 0, "\n".join(lines[i:j]), None))
            i = j
        else:
            j = i + 1
            while (j < len(lines) and lines[j] and not HEADING.match(lines[j]) and not lines[j].startswith(("```", "|"))
                   and not LIST_ITEM.match(lines[j])):
                j += 1
            blocks.append(("para", 0, "\n".join(lines[i:j]), None))
            i = j
    return blocks


def _split(kind, text, max_tokens):
    rows = text.split("\n")
    if kind == "table" and len(rows) > 2:
        head, body = rows[:2], rows[2:]
        pieces, cur = [], []
        for row in body:
            if cur and tokens("\n".join(head + cur + [row])) > max_tokens:
                pieces.append("\n".join(head + cur))
                cur = []
            cur.append(row)
        pieces.append("\n".join(head + cur))
        return pieces
    pieces, cur = [], []
    for row in rows:
        if cur and tokens("\n".join(cur + [row])) > max_tokens:
            pieces.append("\n".join(cur))
            cur = []
        cur.append(row)
    if cur:
        pieces.append("\n".join(cur))
    return pieces


def chunk_markdown(text, max_tokens=260):
    chunks, buf, path, headings = [], [], "Root", {}
    buf_has_heading_only = False

    def flush():
        nonlocal buf
        if buf and not (len(buf) == 1 and buf_has_heading_only):
            chunks.append({"content": "\n\n".join(buf), "header_path": path})
        buf = []

    for kind, level, block, title in _blocks(text):
        if kind == "heading":
            flush()
            headings = {lv: t for lv, t in headings.items() if lv < level}
            headings[level] = title
            path = " > ".join(headings[lv] for lv in sorted(headings))
            buf, buf_has_heading_only = [block], True
            continue
        pieces = _split(kind, block, max_tokens) if tokens(block) > max_tokens else [block]
        for piece in pieces:
            if buf and tokens("\n\n".join(buf + [piece])) > max_tokens:
                if len(buf) == 1 and buf_has_heading_only:
                    # A heading alone does not make a chunk: the heading goes
                    # with the next block, even if that is over the limit
                    pass
                else:
                    flush()
            buf.append(piece)
            buf_has_heading_only = False
    flush()
    return chunks
