def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    lines = [line.rstrip() for line in text.splitlines()]
    blocks = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if not line:
            i += 1
            continue
        if line.startswith('#') and line[1:].lstrip().startswith(' '):
            level = 0
            while level < len(line) and line[level] == '#':
                level += 1
            blocks.append(('heading', level, line))
            i += 1
        elif line.startswith('```'):
            start = i
            i += 1
            while i < n and not lines[i].startswith('```'):
                i += 1
            blocks.append(('code', lines[start:i+1]))
            i += 1
        elif line.startswith('|'):
            start = i
            i += 1
            while i < n and lines[i].startswith('|'):
                i += 1
            blocks.append(('table', lines[start:i]))
            i = start
        elif line.startswith(('- ', '* ', '1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')):
            start = i
            i += 1
            while i < n and (lines[i].startswith(('- ', '* ', '1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')) or
                             lines[i].startswith(('    ', '\t'))):
                i += 1
            blocks.append(('list', lines[start:i]))
            i = start
        else:
            start = i
            i += 1
            while i < n and lines[i] and not (lines[i].startswith('#') and lines[i][1:].lstrip().startswith(' ') or
                                              lines[i].startswith('```') or lines[i].startswith('|') or
                                              lines[i].startswith(('- ', '* ', '1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. '))):
                i += 1
            blocks.append(('paragraph', lines[start:i]))
            i = start

    chunks = []
    current_chunk = []
    header_path = []
    i = 0
    n = len(blocks)

    while i < n:
        block_type, *rest = blocks[i]
        if block_type == 'heading':
            level, heading_line = rest
            header_text = heading_line.lstrip('#').strip()
            while len(header_path) >= level:
                header_path.pop()
            header_path.append(header_text)
            if current_chunk:
                chunks.append({
                    'content': '\n\n'.join(current_chunk),
                    'header_path': ' > '.join(header_path[:-1]) if header_path[:-1] else 'Root'
                })
                current_chunk = []
            current_chunk.append(heading_line)
            i += 1
        else:
            block_lines = rest[0]
            block_text = '\n'.join(block_lines)
            if tokens(block_text) > max_tokens:
                if block_type == 'table':
                    header_row = block_lines[0]
                    separator_row = block_lines[1]
                    rows = block_lines[2:]
                    pieces = []
                    current_piece = [header_row, separator_row]
                    for row in rows:
                        if tokens('\n'.join(current_piece + [row])) > max_tokens:
                            pieces.append(current_piece)
                            current_piece = [header_row, separator_row]
                        current_piece.append(row)
                    if current_piece:
                        pieces.append(current_piece)
                    for piece in pieces:
                        if current_chunk and tokens('\n\n'.join(current_chunk + [piece])) <= max_tokens:
                            current_chunk.append(piece)
                        else:
                            if current_chunk:
                                chunks.append({
                                    'content': '\n\n'.join(current_chunk),
                                    'header_path': ' > '.join(header_path) if header_path else 'Root'
                                })
                            current_chunk = [piece]
                else:
                    pieces = []
                    current_piece = []
                    for line in block_lines:
                        if tokens('\n'.join(current_piece + [line])) > max_tokens:
                            pieces.append(current_piece)
                            current_piece = []
                        current_piece.append(line)
                    if current_piece:
                        pieces.append(current_piece)
                    for piece in pieces:
                        if current_chunk and tokens('\n\n'.join(current_chunk + [piece])) <= max_tokens:
                            current_chunk.append(piece)
                        else:
                            if current_chunk:
                                chunks.append({
                                    'content': '\n\n'.join(current_chunk),
                                    'header_path': ' > '.join(header_path) if header_path else 'Root'
                                })
                            current_chunk = [piece]
            else:
                if current_chunk and tokens('\n\n'.join(current_chunk + [block_text])) <= max_tokens:
                    current_chunk.append(block_text)
                else:
                    if current_chunk:
                        chunks.append({
                            'content': '\n\n'.join(current_chunk),
                            'header_path': ' > '.join(header_path) if header_path else 'Root'
                        })
                    current_chunk = [block_text]
            i += 1

    if current_chunk:
        chunks.append({
            'content': '\n\n'.join(current_chunk),
            'header_path': ' > '.join(header_path) if header_path else 'Root'
        })

    return chunks
