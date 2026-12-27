import re
from typing import List, Dict, Tuple

def tokens(s: str) -> int:
    return max(1, len(s) // 4)

def chunk_markdown(text: str, max_tokens: int = 260) -> List[Dict[str, str]]:
    # Parse text into blocks
    blocks = parse_blocks(text)
    
    chunks = []
    current_chunk = []
    header_path = []
    
    i = 0
    while i < len(blocks):
        block = blocks[i]
        
        # If it's a heading, always start a new chunk
        if block["type"] == "heading":
            # If there are accumulated blocks, flush them first
            if current_chunk:
                chunks.append(create_chunk(current_chunk, header_path.copy(), max_tokens))
                current_chunk = []
            
            # Add the heading as the first block of this new chunk
            current_chunk.append(block)
            # Update header path
            level = block["level"]
            title = block["content"].strip()
            
            # Replace headings at this level and deeper
            if len(header_path) >= level:
                header_path = header_path[:level-1] + [title]
            else:
                header_path.append(title)
            
            # If the next block is also a heading, don't create a chunk yet
            if i + 1 < len(blocks) and blocks[i+1]["type"] == "heading":
                i += 1
                continue
            
            # Otherwise, flush this chunk (which contains only the heading)
            chunks.append(create_chunk(current_chunk, header_path.copy(), max_tokens))
            current_chunk = []
            
        else:
            # For non-heading blocks, check if we can add it to current chunk
            # First, simulate adding this block and see if it fits
            test_chunk = current_chunk + [block]
            test_content = "\n\n".join(b["content"] for b in test_chunk)
            if tokens(test_content) <= max_tokens:
                current_chunk.append(block)
            else:
                # Need to flush the current chunk, then start new one with this block
                if current_chunk:
                    chunks.append(create_chunk(current_chunk, header_path.copy(), max_tokens))
                    current_chunk = []
                
                # If this block alone is larger than max_tokens, split it
                if tokens(block["content"]) > max_tokens:
                    # Split the block and add pieces
                    split_blocks = split_large_block(block, max_tokens)
                    for sb in split_blocks:
                        current_chunk.append(sb)
                    chunks.append(create_chunk(current_chunk, header_path.copy(), max_tokens))
                    current_chunk = []
                else:
                    # Add this block to a new chunk
                    current_chunk.append(block)
            
        i += 1
    
    # Flush any remaining blocks
    if current_chunk:
        chunks.append(create_chunk(current_chunk, header_path.copy(), max_tokens))
    
    return chunks

def parse_blocks(text: str) -> List[Dict[str, str]]:
    lines = text.splitlines()
    blocks = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        
        # Skip empty lines
        if not line.strip():
            i += 1
            continue
            
        stripped_line = line.rstrip()
        
        # Check for heading
        heading_match = re.match(r'^(#{1,6})\s+(.*)', stripped_line)
        if heading_match:
            level = len(heading_match.group(1))
            content = stripped_line[level+1:].strip()
            blocks.append({"type": "heading", "level": level, "content": content})
            i += 1
            continue
            
        # Check for code block
        if stripped_line.startswith("```"):
            start = i
            while i < len(lines):
                i += 1
                if i >= len(lines) or lines[i].rstrip() == "```":
                    break
            end = i
            content = "\n".join(lines[start:end+1])
            blocks.append({"type": "code", "content": content})
            i += 1
            continue
            
        # Check for table
        if stripped_line.startswith("|"):
            start = i
            while i < len(lines) and lines[i].strip() and lines[i].startswith("|"):
                i += 1
            end = i
            content = "\n".join(lines[start:end])
            blocks.append({"type": "table", "content": content})
            continue
            
        # Check for list item
        list_match = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)', stripped_line)
        if list_match:
            start = i
            indent = len(list_match.group(1))
            content = stripped_line[indent + len(list_match.group(2)) + 1:].strip()
            i += 1
            
            # Collect all indented lines under this item
            while i < len(lines):
                line = lines[i]
                if not line.strip():
                    i += 1
                    continue
                    
                if line.startswith(" " * (indent + 1)):
                    content += "\n" + line.rstrip()
                    i += 1
                    continue
                elif re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)', line):
                    break
                else:
                    # Regular paragraph, not indented under this list item
                    break
                    
            blocks.append({"type": "list", "content": content})
            continue
            
        # Default to paragraph
        start = i
        while i < len(lines) and lines[i].strip():
            i += 1
        end = i
        content = "\n".join(lines[start:end]).rstrip()
        blocks.append({"type": "paragraph", "content": content})
    
    return blocks

def create_chunk(blocks: List[Dict[str, str]], header_path: List[str], max_tokens: int) -> Dict[str, str]:
    if not blocks:
        return {"content": "", "header_path": " > ".join(header_path) if header_path else "Root"}
    
    # If the first block is a heading and it's the only one, don't include it in the content
    # But it still sets the header path for what follows
    
    content = "\n\n".join(b["content"] for b in blocks)
    return {"content": content, "header_path": " > ".join(header_path) if header_path else "Root"}

def split_large_block(block: Dict[str, str], max_tokens: int) -> List[Dict[str, str]]:
    if block["type"] == "table":
        # Split table into pieces of rows
        lines = block["content"].splitlines()
        pieces = []
        i = 0
        while i < len(lines):
            # Start with header row and separator
            piece_lines = [lines[i]]
            i += 1
            if i < len(lines):
                piece_lines.append(lines[i])
                i += 1
                
            # Add rows until the limit is reached
            while i < len(lines) and lines[i].startswith("|"):
                test_lines = piece_lines + [lines[i]]
                test_content = "\n".join(test_lines)
                if tokens(test_content) <= max_tokens:
                    piece_lines.append(lines[i])
                    i += 1
                else:
                    break
            
            pieces.append({"type": "table", "content": "\n".join(piece_lines)})
        return pieces
    
    else:
        # Split other blocks at line boundaries
        lines = block["content"].splitlines()
        pieces = []
        current_piece = ""
        
        for line in lines:
            if not current_piece:
                current_piece = line
            elif tokens(current_piece + "\n" + line) <= max_tokens:
                current_piece += "\n" + line
            else:
                # Start a new piece
                pieces.append({"type": block["type"], "content": current_piece})
                current_piece = line
        
        if current_piece:
            pieces.append({"type": block["type"], "content": current_piece})
        
        return pieces
