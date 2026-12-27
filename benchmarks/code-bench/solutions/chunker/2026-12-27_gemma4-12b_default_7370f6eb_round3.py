import re

def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    """
    Splits a Markdown document into chunks for a search index.
    """
    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    # Strip trailing whitespace from each line
    lines = [line.rstrip() for line in text.split('\n')]
    blocks = []
    i = 0
    
    # Block Parsing
    while i < len(lines):
        line = lines[i]
        if not line:
            i += 1
            continue
        
        if line.startswith('```'):
            # Code block
            start = i
            while i < len(lines) and not lines[i].startswith('```'):
                i += 1
            if i < len(lines):
                blocks.append({"type": "code", "content": "\n".join(lines[start:i+1])})
                i += 1
            else:
                blocks.append({"type": "code", "content": "\n".join(lines[start:])})
                i = len(lines)
        elif line.startswith('|'):
            # Table block
            start = i
            while i < len(lines) and lines[i].startswith('|'):
                i += 1
            block_lines = lines[start:i]
            blocks.append({"type": "table", "content": "\n".join(block_lines), "lines": block_lines})
        elif re.match(r'^([-*]|\d+\.)\s', line):
            # List block
            start = i
            while i < len(lines):
                l = lines[i]
                if re.match(r'^([-*]|\d+\.)\s', l) or (l and (l.startswith(' ') or l.startswith('\t'))):
                    i += 1
                else:
                    break
            blocks.append({"type": "list", "content": "\n".join(lines[start:i])})
        elif re.match(r'^#{1,6}\s', line):
            # Heading block
            level = len(line.split(' ', 1)[0])
            blocks.append({"type": "heading", "level": level, "content": line})
            i += 1
        else:
            # Paragraph block
            start = i
            while i < len(lines):
                l = lines[i]
                if not l: break
                if re.match(r'^#{1,6}\s', l): break
                if l.startswith('|'): break
                if l.startswith('```'): break
                if re.match(r'^([-*]|\d+\.)\s', l): break
                i += 1
            if i > start:
                blocks.append({"type": "paragraph", "content": "\n".join(lines[start:i])})
            else:
                i += 1

    def split_block(block, max_tokens):
        if block["type"] == "table":
            lines = block["lines"]
            if len(lines) < 2:
                return [block["content"]]
            header, separator = lines[0], lines[1]
            rows = lines[2:]
            pieces = []
            current_rows = [header, separator]
            for row in rows:
                if tokens("\n".join(current_rows + [row])) <= max_tokens:
                    current_rows.append(row)
                else:
                    pieces.append("\n".join(current_rows))
                    current_rows = [header, separator, row]
            if current_rows:
                pieces.append("\n".join(current_rows))
            return pieces
        else:
            block_lines = block["content"].split('\n')
            pieces = []
            current_lines = []
            for line in block_lines:
                if not current_lines:
                    current_lines.append(line)
                elif tokens("\n".join(current_lines + [line])) <= max_tokens:
                    current_lines.append(line)
                else:
                    pieces.append("\n".join(current_lines))
                    current_lines = [line]
            if current_lines:
                pieces.append("\n".join(current_lines))
            return pieces

    # Chunking Logic
    chunks = []
    current_chunk_content = [] # List of dicts with "type" and "content"
    current_header_path = [] # List of (level, name) tuples
    is_forced_block = False

    for block in blocks:
        if block["type"] == "heading":
            # Rule 4: Finalize previous chunk
            if current_chunk_content:
                # Rule 4: A heading alone is no chunk.
                if len(current_chunk_content) > 1 or current_chunk_content[0]["type"] != "heading":
                    chunks.append({
                        "content": "\n\n".join([b["content"] for b in current_chunk_content]),
                        "header_path": " > ".join([item[1] for item in current_header_path]) or "Root"
                    })
            
            # Rule 3: Update header path
            new_level = block["level"]
            new_name = block["content"].split(' ', 1)[1].strip()
            current_header_path = [item for item in current_header_path if item[0] < new_level]
            current_header_path.append((new_level, new_name))
            
            # Rule 2: A heading always starts a new chunk.
            current_chunk_content = [{"type": "heading", "content": block["content"]}]
            is_forced_block = True
        else:
            pieces = split_block(block, max_tokens)
            for piece in pieces:
                if is_forced_block:
                    # Rule 2: The block after a heading stays with it.
                    current_chunk_content.append({"type": "other", "content": piece})
                    is_forced_block = False
                else:
                    if not current_chunk_content:
                        current_chunk_content.append({"type": "other", "content": piece})
                    else:
                        # Rule 1: Normal chunking logic
                        joined_content = "\n\n".join([b["content"] for b in current_chunk_content]) + "\n\n" + piece
                        if tokens(joined_content) <= max_tokens:
                            current_chunk_content.append({"type": "other", "content": piece})
                        else:
                            # Finalize current chunk
                            if len(current_chunk_content) > 1 or current_chunk_content[0]["type"] != "heading":
                                chunks.append({
                                    "content": "\n\n".join([b["content"] for b in current_chunk_content]),
                                    "header_path": " > ".join([item[1] for item in current_header_path]) or "Root"
                                })
                            # Start new chunk
                            current_chunk_content = [{"type": "other", "content": piece}]
                        
    # Final chunk
    if current_chunk_content:
        if len(current_chunk_content) > 1 or current_chunk_content[0]["type"] != "heading":
            chunks.append({
                "content": "\n\n".join([b["content"] for b in current_chunk_content]),
                "header_path": " > ".join([item[1] for item in current_header_path]) or "Root"
            })
        
    return chunks
