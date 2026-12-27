def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    """
    Splits a Markdown document into chunks for a search index.
    """

    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    def is_list_start(l: str) -> bool:
        if l.startswith('- ') or l.startswith('* '):
            return True
        idx = l.find('. ')
        if idx != -1 and idx > 0 and l[:idx].isdigit():
            return True
        return False

    def get_blocks(text: str):
        lines = [l.rstrip() for l in text.splitlines()]
        blocks = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if not line:
                i += 1
                continue
            
            # Heading
            lvl = 0
            while lvl < len(line) and line[lvl] == '#':
                lvl += 1
            if 1 <= lvl <= 6 and lvl < len(line) and line[lvl] == ' ':
                blocks.append({'type': 'heading', 'level': lvl, 'text': line})
                i += 1
                continue
                
            # Code Block
            if line.startswith('```'):
                start = i
                i += 1
                while i < len(lines) and not lines[i].startswith('```'):
                    i += 1
                if i < len(lines):
                    i += 1
                blocks.append({'type': 'code', 'text': '\n'.join(lines[start:i])})
                continue
                
            # Table
            if line.startswith('|'):
                start = i
                while i < len(lines) and lines[i].startswith('|'):
                    i += 1
                blocks.append({'type': 'table', 'rows': lines[start:i]})
                continue
                
            # List
            if is_list_start(line):
                start = i
                i += 1
                while i < len(lines):
                    l = lines[i]
                    if not l: break
                    if is_list_start(l) or l.startswith(' ') or l.startswith('\t'):
                        i += 1
                    else:
                        break
                blocks.append({'type': 'list', 'text': '\n'.join(lines[start:i])})
                continue
                
            # Paragraph
            start = i
            while i < len(lines):
                l = lines[i]
                if not l: break
                lvl = 0
                while lvl < len(l) and l[lvl] == '#': lvl += 1
                if (1 <= lvl <= 6 and lvl < len(l) and l[lvl] == ' ') or \
                   l.startswith('```') or \
                   l.startswith('|') or \
                   is_list_start(l):
                    break
                i += 1
            blocks.append({'type': 'paragraph', 'text': '\n'.join(lines[start:i])})
        return blocks

    def split_text_block(text: str, max_tokens: int):
        lines = text.split('\n')
        pieces = []
        current_piece = []
        for line in lines:
            potential_text = '\n'.join(current_piece + [line])
            if tokens(potential_text) <= max_tokens or not current_piece:
                current_piece.append(line)
            else:
                pieces.append('\n'.join(current_piece))
                current_piece = [line]
        if current_piece:
            pieces.append('\n'.join(current_piece))
        return pieces

    def split_table(rows: list[str], max_tokens: int):
        if not rows: return []
        header = rows[0]
        sep = rows[1] if len(rows) > 1 else ""
        pieces = []
        current_rows = [header]
        if sep: current_rows.append(sep)
        
        for i in range(2 if sep else 1, len(rows)):
            row = rows[i]
            potential_text = '\n'.join(current_rows + [row])
            if tokens(potential_text) <= max_tokens:
                current_rows.append(row)
            else:
                pieces.append('\n'.join(current_rows))
                current_rows = [header]
                if sep: current_rows.append(sep)
                current_rows.append(row)
        if current_rows:
            pieces.append('\n'.join(current_rows))
        return pieces

    def split_blocks(blocks: list[dict], max_tokens: int):
        all_pieces = []
        for b in blocks:
            if b['type'] == 'heading':
                all_pieces.append(b)
            elif b['type'] == 'table':
                for pt in split_table(b['rows'], max_tokens):
                    all_pieces.append({'type': 'text', 'text': pt})
            else:
                for pt in split_text_block(b['text'], max_tokens):
                    all_pieces.append({'type': 'text', 'text': pt})
        return all_pieces

    def get_path(active_headings: list) -> str:
        if not active_headings:
            return "Root"
        return " > ".join([h[1] for h in active_headings])

    def update_path(active_headings: list, level: int, text: str):
        while active_headings and active_headings[-1][0] >= level:
            active_headings.pop()
        active_headings.append((level, text))

    def get_piece_text(p: dict) -> str:
        return p['text']

    # Main execution
    blocks = get_blocks(text)
    pieces = split_blocks(blocks, max_tokens)
    
    chunks = []
    current_chunk_pieces = []
    pending_heading = None
    active_headings = []

    for p in pieces:
        if p['type'] == 'heading':
            if current_chunk_pieces:
                chunks.append({
                    "content": '\n\n'.join([get_piece_text(x) for x in current_chunk_pieces]),
                    "header_path": get_path(active_headings)
                })
                current_chunk_pieces = []
            
            # Update heading path
            h_text = p['text'][p['text'].find(' ') + 1:]
            update_path(active_headings, p['level'], h_text)
            pending_heading = p
        else:
            if pending_heading:
                current_chunk_pieces = [pending_heading, p]
                pending_heading = None
            elif current_chunk_pieces:
                content_so_far = '\n\n'.join([get_piece_text(x) for x in current_chunk_pieces])
                potential_content = content_so_far + '\n\n' + get_piece_text(p)
                if tokens(potential_content) <= max_tokens:
                    current_chunk_pieces.append(p)
                else:
                    chunks.append({
                        "content": content_so_far,
                        "header_path": get_path(active_headings)
                    })
                    current_chunk_pieces = [p]
            else:
                current_chunk_pieces = [p]

    if current_chunk_pieces:
        chunks.append({
            "content": '\n\n'.join([get_piece_text(x) for x in current_chunk_pieces]),
            "header_path": get_path(active_headings)
        })

    return chunks
