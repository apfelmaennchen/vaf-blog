import re

_LIST_RE = re.compile(r'^(?:- |\* |[0-9]+\. )')


def _tokens(s):
    return max(1, len(s) // 4)


def _heading_level(line):
    i = 0
    n = len(line)
    while i < n and line[i] == '#':
        i += 1
    if 1 <= i <= 6 and i < n and line[i] == ' ':
        return i
    return 0


def _starts_block(line):
    if line.startswith('```'):
        return 'code'
    if line.startswith('|'):
        return 'table'
    if _heading_level(line):
        return 'heading'
    if _LIST_RE.match(line):
        return 'list'
    return None


def _parse_blocks(lines):
    blocks = []
    n = len(lines)
    i = 0
    while i < n:
        line = lines[i]
        if not line:
            i += 1
            continue
        if line.startswith('```'):
            j = i + 1
            while j < n and not lines[j].startswith('```'):
                j += 1
            if j < n:
                j += 1
            blocks.append({'type': 'code', 'lines': lines[i:j]})
            i = j
            continue
        if line.startswith('|'):
            j = i
            while j < n and lines[j].startswith('|'):
                j += 1
            blocks.append({'type': 'table', 'lines': lines[i:j]})
            i = j
            continue
        level = _heading_level(line)
        if level:
            blocks.append({
                'type': 'heading',
                'lines': [line],
                'level': level,
                'title': line[level + 1:].strip(),
            })
            i += 1
            continue
        if _LIST_RE.match(line):
            j = i
            while j < n:
                l = lines[j]
                if not l:
                    break
                if _LIST_RE.match(l) or l[0] in ' \t':
                    j += 1
                else:
                    break
            blocks.append({'type': 'list', 'lines': lines[i:j]})
            i = j
            continue
        j = i
        while j < n and lines[j] and _starts_block(lines[j]) is None:
            j += 1
        blocks.append({'type': 'paragraph', 'lines': lines[i:j]})
        i = j
    return blocks


def _split_lines(lines, max_tokens):
    pieces = []
    cur = []
    for line in lines:
        if cur and _tokens('\n'.join(cur + [line])) > max_tokens:
            pieces.append('\n'.join(cur))
            cur = [line]
        else:
            cur.append(line)
    if cur:
        pieces.append('\n'.join(cur))
    return pieces


def _split_table(lines, max_tokens):
    head = lines[:2]
    rows = lines[2:]
    pieces = []
    cur = []
    for row in rows:
        if cur and _tokens('\n'.join(head + cur + [row])) > max_tokens:
            pieces.append('\n'.join(head + cur))
            cur = [row]
        else:
            cur.append(row)
    if cur:
        pieces.append('\n'.join(head + cur))
    if not pieces:
        pieces = ['\n'.join(lines)]
    return pieces


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    lines = [ln.rstrip() for ln in text.splitlines()]
    blocks = _parse_blocks(lines)

    items = []
    for block in blocks:
        if block['type'] == 'heading':
            items.append({
                'kind': 'heading',
                'content': block['lines'][0],
                'level': block['level'],
                'title': block['title'],
            })
            continue
        content = '\n'.join(block['lines'])
        if _tokens(content) > max_tokens:
            if block['type'] == 'table':
                pieces = _split_table(block['lines'], max_tokens)
            else:
                pieces = _split_lines(block['lines'], max_tokens)
        else:
            pieces = [content]
        for piece in pieces:
            items.append({'kind': 'other', 'content': piece})

    chunks = []
    cur_pieces = []
    cur_path = 'Root'
    path_stack = []

    def cur_path_str():
        if not path_stack:
            return 'Root'
        return ' > '.join(t for _, t in path_stack)

    def update_stack(level, title):
        while path_stack and path_stack[-1][0] >= level:
            path_stack.pop()
        path_stack.append((level, title))

    def close_chunk():
        nonlocal cur_pieces, cur_path
        if cur_pieces:
            if not (len(cur_pieces) == 1 and cur_pieces[0]['kind'] == 'heading'):
                chunks.append({
                    'content': '\n\n'.join(p['content'] for p in cur_pieces),
                    'header_path': cur_path,
                })
            cur_pieces = []

    for item in items:
        if item['kind'] == 'heading':
            close_chunk()
            update_stack(item['level'], item['title'])
            cur_path = cur_path_str()
            cur_pieces = [item]
        else:
            if not cur_pieces:
                cur_pieces = [item]
                cur_path = cur_path_str()
            elif len(cur_pieces) == 1 and cur_pieces[0]['kind'] == 'heading':
                cur_pieces.append(item)
            else:
                new_content = '\n\n'.join(p['content'] for p in cur_pieces) + '\n\n' + item['content']
                if _tokens(new_content) <= max_tokens:
                    cur_pieces.append(item)
                else:
                    close_chunk()
                    cur_pieces = [item]
                    cur_path = cur_path_str()
    close_chunk()
    return chunks
