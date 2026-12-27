import re
from typing import List, Dict

def tokens(s: str) -> int:
    """Calculates estimated token count."""
    return max(1, len(s) // 4)

def parse_blocks(text: str) -> List[Dict[str, List[str]]]:
    """
    Reads text and segments it into blocks based on structural rules, 
    preserving stripped lines.
    Each block is a dict: {'type': str, 'lines': list[str]}
    """
    if not isinstance(text, str):
        return []
        
    # Using split('\n\n') assumes block isolation, which is required by the spec
    raw_chunks = text.split('\n\n')
    blocks = []
    
    for raw_chunk in raw_chunks:
        # Use splitlines() to handle various newline types, then rstrip() for trailing whitespace
        lines = [line.rstrip() for line in raw_chunk.splitlines()]
        if not lines:
            continue
        
        block_type = None
        
        # 1. Code Block Check
        if lines[0].startswith('```'):
            block_type = 'code'
            
        # 2. Heading Check
        elif lines[0].startswith('#'):
            # Check for 1 to 6 hashes followed by a space
            if re.match(r'^#+\s', lines[0]):
                block_type = 'heading'
            
        # 3. Table Check
        elif lines[0].startswith('|'):
            # Ensure all lines look like table rows (lstrip ensures alignment handling)
            is_table = True
            for line in lines:
                if not line.lstrip().startswith('|'):
                    is_table = False
                    break
            # Need at least a header and separator
            if is_table and len(lines) >= 2: 
                block_type = 'table'
                
        # 4. List Check
        # Check for standard markdown list items: -, *, or 1., 2., etc.
        elif any(line.strip().startswith(marker) for marker in ('- ', '* ')) or re.match(r'^\d+\.\s', lines[0]):
            # Treat the whole contiguous chunk as a list
            block_type = 'list'
        
        # 5. Paragraph (Default)
        elif lines[0]:
            block_type = 'paragraph'
        
        if block_type:
            blocks.append({'type': block_type, 'lines': lines})
            
    return blocks

def chunk_markdown(text: str, max_tokens: int = 260) -> List[Dict[str, str]]:
    """
    Splits a Markdown document into chunks, respecting token limits and structural rules.
    """
    if not isinstance(text, str):
        return []
        
    blocks = parse_blocks(text)
    final_chunks: List[Dict[str, str]] = []

    # State tracking
    current_chunk_blocks: List[Dict] = []  # Stores blocks currently forming the chunk
    active_path: str = "Root"            # The path of the currently active section
    
    # A flag indicating if we are currently processing content before the first heading
    is_in_root = True 

    def calculate_chunk_size(blocks_list: List[Dict]) -> int:
        """Calculates tokens for a sequence of blocks joined by two newlines."""
        if not blocks_list:
            return 0
        
        content_list = []
        for block in blocks_list:
            content_list.extend(block['lines'])
        
        # Joining lines within blocks, then blocks themselves, using \n\n
        combined_text = "\n\n".join(content_list)
        return tokens(combined_text)

    def commit_chunk(current_blocks: List[Dict], path: str) -> bool:
        """Finalizes and stores the current chunk if it meets criteria."""
        if not current_blocks:
            return False
        
        # Rule 4 Check: If the only content is a single heading block, it's no chunk.
        if len(current_blocks) == 1 and current_blocks[0].get('type') == 'heading':
            return False

        # Finalize and store
        final_chunks.append({
            "content": "\n\n".join(block['lines'] for block in current_blocks),
            "header_path": path
        })
        return True


    # --- Main Loop ---
    
    for block in blocks:
        B_type = block['type']
        
        # 1. Handle Heading Block (Rule 2: Always starts a new chunk)
        if B_type == 'heading':
            heading_line = block['lines'][0]
            
            # Extract heading text (e.g., "# Contract" -> "Contract")
            match = re.match(r'^(#+)\s*(.*)', heading_line)
            if not match:
                continue # Should not happen if parse_blocks is correct

            level = len(match.group(1))
            heading_text = match.group(2).strip()
            
            # Determine new path (Rule 3)
            if active_path == "Root":
                new_path = heading_text
            else:
                current_components = active_path.split(" > ")
                
                # Truncate components to length (level - 1) and append the new heading text
                new_components = current_components[:level - 1] + [heading_text]
                new_path = " > ".join(new_components)
            
            # If there was a pending chunk, commit it first (if valid).
            if current_chunk_blocks:
                commit_chunk(current_chunk_blocks, active_path)
                
            # Start a new chunk with the heading
            current_chunk_blocks = [block]
            active_path = new_path
            is_in_root = False
            
            continue # Done processing this heading block

        # 2. Handle Non-Heading Block
        
        if not current_chunk_blocks:
            # Case A: Start of file, no heading seen yet (Root content)
            if is_in_root:
                active_path = "Root"
                current_chunk_blocks = [block]
                is_in_root = False
                continue
            # Safety break if structure is somehow corrupted
            else:
                continue

        # Case B: Content Block. Check capacity and handle splitting.
        
        size_if_added = calculate_chunk_size(current_chunk_blocks + [block])
        
        if size_if_added <= max_tokens:
            # It fits, append it
            current_chunk_blocks.append(block)
        else:
            # It overflows. Must commit the existing chunk first.
            
            # Commit current chunk
            commit_chunk(current_chunk_blocks, active_path)
            
            # Start a new chunk with the overflowing block B (Splitting required)
            pieces: List[Dict] = []
            
            if B_type == 'table':
                # Rule 5: Table splitting
                all_rows = block['lines']
                
                if len(all_rows) < 2: 
                    # Too short to be a valid splitable table (should be caught in parsing, but safe guard)
                    pieces.append(block)
                else:
                    header_row = all_rows[0]
                    separator_row = all_rows[1]
                    data_rows = all_rows[2:]
                    
                    current_piece_lines = [header_row, separator_row]
                    
                    for row in data_rows:
                        # Check size if adding this row
                        # Simulate the content of the piece if adding this row (Header + Separator + accumulated rows + new row)
                        temp_content_list = current_piece_lines + [row]
                        temp_content = "\n\n".join(temp_content_list)
                        
                        if tokens(temp_content) > max_tokens:
                            # Commit the current piece (Header + Separator + accumulated rows)
                            pieces.append({'type': 'table', 'lines': list(current_piece_lines)})
                            # Start new piece with the current row, retaining header/separator
                            current_piece_lines = [header_row, separator_row, row]
                        else:
                            current_piece_lines.append(row)
                    
                    # Add the last piece
                    pieces.append({'type': 'table', 'lines': current_piece_lines})
                
            else: # Paragraph, List, Code (Line-based splitting)
                
                lines = block['lines']
                current_piece_lines = []
                
                for line in lines:
                    # Check size if adding this line
                    temp_content_list = current_piece_lines + [line]
                    temp_content = "\n\n".join(temp_content_list)
                    
                    if tokens(temp_content) > max_tokens:
                        # Commit current piece
                        pieces.append({'type': B_type, 'lines': list(current_piece_lines)})
                        # Start new piece with the current line
                        current_piece_lines = [line]
                    else:
                        current_piece_lines.append(line)
                
                # Add the last piece
                pieces.append({'type': B_type, 'lines': current_piece_lines})
                
            # --- Apply Pieces ---
            
            for piece in pieces:
                # Start a new chunk with the piece. The path remains the same.
                current_chunk_blocks = [piece]
                # active_path remains unchanged during splitting of non-heading blocks

    # Commit any remaining chunk
    commit_chunk(current_chunk_blocks, active_path)
    
    return final_chunks
