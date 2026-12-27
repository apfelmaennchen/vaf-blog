import re

def tokens(s: str) -> int:
    """Estimates the number of tokens in a string."""
    return max(1, len(s) // 4)

def is_heading(line: str) -> bool:
    """Checks if a line is a heading."""
    return bool(re.match(r'^#{1,6} ', line))

def get_heading_level(line: str) -> int:
    """Returns the level of a heading."""
    return line.count('#')

def get_heading_text(line: str) -> str:
    """Returns the text content of a heading line."""
    return line.split(' ', 1)[1]

def is_list_start(line: str) -> bool:
    """Checks if a line is the start of a list."""
    if line.startswith('- ') or line.startswith('* '):
        return True
    return bool(re.match(r'^[0-9]+\. ', line))

def get_blocks(text: str) -> list[dict]:
    """Parses the Markdown text into a list of blocks."""
    lines = [line.rstrip() for line in text.split('\n')]
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line:
            i += 1
            continue
        
        if is_heading(line):
            level = get_heading_level(line)
            blocks.append({'type': 'heading', 'level': level, 'content': line})
            i += 1
        elif line.startswith('```'):
            start_i = i
            i += 1
            while i < n and not lines[i].startswith('```'):
                i += 1
            if i < n:
                i += 1
                blocks.append({'type': 'code_block', 'content': '\n'.join(lines[start_i:i])})
            else:
                blocks.append({'type': 'code_block', 'content': '\n'.join(lines[start_i:i])})
        elif line.startswith('|'):
            start_i = i
            while i < n and lines[i].startswith('|'):
                i += 1
            content = '\n'.join(lines[start_i:i])
            blocks.append({'type': 'table', 'content': content, 'lines': lines[start_i:i]})
        elif is_list_start(line):
            start_i = i
            i += 1
            while i < n:
                if not lines[i]:
                    break
                if lines[i].startswith(' ') or lines[i].startswith('\t') or is_list_start(lines[i]):
                    i += 1
                else:
                    break
            blocks.append({'type': 'list', 'content': '\n'.join(lines[start_i:i])})
        else:
            start_i = i
            while i < n and lines[i] and not is_heading(lines[i]) and not lines[i].startswith('```') and not lines[i].startswith('|') and not is_list_start(lines[i]):
                i += 1
            blocks.append({'type': 'paragraph', 'content': '\n'.join(lines[start_i:i])})
    return blocks

def split_table(table_lines: list[str], max_tokens: int) -> list[str]:
    """Splits a table into pieces according to the specification."""
    if len(table_lines) <= 2:
        return ['\n'.join(table_lines)]
    header_sep = table_lines[:2]
    remaining = table_lines[2:]
    pieces = []
    idx = 0
    while idx < len(remaining):
        current_piece = list(header_sep)
        while idx < len(remaining):
            if tokens('\n'.join(current_piece + [remaining[idx]])) <= max_tokens:
                current_piece.append(remaining[idx])
                idx += 1
            else:
                if len(current_piece) == 2:
                    current_piece.append(remaining[idx])
                    idx += 1
                break
        pieces.append('\n'.join(current_piece))
    return pieces

def split_other(lines: list[str], max_tokens: int) -> list[str]:
    """Splits non-table blocks into pieces at line breaks."""
    if not lines:
        return []
    pieces = []
    current_piece = []
    for line in lines:
        if not current_piece:
            current_piece.append(line)
        else:
            if tokens('\n'.join(current_piece + [line])) <= max_tokens:
                current_piece.append(line)
            else:
                pieces.append('\n'.join(current_piece))
                current_piece = [line]
    if current_piece:
        pieces.append('\n'.join(current_piece))
    return pieces

def split_blocks(blocks: list[dict], max_tokens: int) -> list[dict]:
    """Splits blocks larger than max_tokens into multiple pieces."""
    new_blocks = []
    for block in blocks:
        if block['type'] == 'table' and tokens(block['content']) > max_tokens:
            if len(block['lines']) > 2:
                pieces = split_table(block['lines'], max_tokens)
                for p in pieces:
                    new_blocks.append({'type': 'table', 'content': p, 'lines': p.split('\n')})
            else:
                new_blocks.append(block)
        elif tokens(block['content']) > max_tokens:
            lines = block['content'].split('\n')
            pieces = split_other(lines, max_tokens)
            for p in pieces:
                new_blocks.append({'type': 'other', 'content': p})
        else:
            new_blocks.append(block)
    return new_blocks

def create_chunk(blocks: list[dict], path: list[str]) -> dict[str, str]:
    """Converts a list of blocks into a single chunk dict."""
    content = "\n\n".join(b['content'] for b in blocks)
    return {"content": content, "header_path": " > ".join(path)}

def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    """Splits Markdown text into chunks for a search index."""
    raw_blocks = get_blocks(text)
    blocks = split_blocks(raw_blocks, max_tokens)
    
    chunks = []
    current_chunk_blocks = []
    current_path = ["Root"]
    
    for block in blocks:
        if block['type'] == 'heading':
            if len(current_chunk_blocks) > 1:
                chunks.append(create_chunk(current_chunk_blocks, current_path))
            elif len(current_chunk_blocks) == 1 and current_chunk_blocks[0]['type'] != 'heading':
                chunks.append(create_chunk(current_chunk_blocks, current_path))
            
            new_path = current_path[:]
            while len(new_path) >= block['level']:
                new_path.pop()
            new_path.append(get_heading_text(block['content']))
            current_path = new_path
            current_chunk_blocks = [block]
        else:
            if not current_chunk_blocks:
                current_chunk_blocks = [block]
            elif len(current_chunk_blocks) == 1 and current_chunk_blocks[0]['type'] == 'heading':
                current_chunk_blocks.append(block)
            else:
                if tokens("\n\n".join(b['content'] for b in current_chunk_blocks) + "\n\n" + block['content']) <= max_tokens:
                    current_chunk_blocks.append(block)
                else:
                    chunks.append(create_chunk(current_chunk_blocks, current_path))
                    current_chunk_blocks = [block]
    
    if len(current_chunk_blocks) > 1:
        chunks.append(create_chunk(current_chunk_blocks, current_path))
    elif len(current_chunk_blocks) == 1 and current_chunk_blocks[0]['type'] != 'heading':
        chunks.append(create_chunk(current_chunk_blocks, current_path))
        
    return chunks
