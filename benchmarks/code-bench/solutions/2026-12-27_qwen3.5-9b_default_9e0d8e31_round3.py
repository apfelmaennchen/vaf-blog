def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    def tokens(s: str) -> int:
        if not s:
            return 0
        return max(1, len(s) // 4)
    
    def is_heading(line: str) -> tuple[int, bool] | None:
        """Returns (level, True) if heading, else None."""
        stripped = line.rstrip()
        if not stripped or not stripped.startswith('#'):
            return None
        hash_count = len(stripped) - len(stripped.lstrip('#'))
        rest = stripped[hash_count:].lstrip()
        # Rest must start with space or be empty for trailing whitespace handling
        if hash_count == 0:
            return None
        if rest and not rest.startswith(' '):
            return None
        level = hash_count
        return (level, True)
    
    def is_code_block_start(line: str) -> bool:
        stripped = line.strip()
        return stripped.startswith('```')
    
    def is_table_start(line: str) -> bool:
        stripped = line.rstrip()
        return stripped.startswith('|') if stripped else False
    
    def is_list_item(line: str) -> bool:
        stripped = line.lstrip()
        return (stripped.startswith('- ') or 
                stripped.startswith('* ') or
                (len(stripped) >= 3 and stripped[0].isdigit() and stripped[-2:] == '. '))
    
    def parse_blocks(text: str) -> list[tuple]:
        if not text.strip():
            return []
        
        lines = [line.rstrip() for line in text.split('\n')]
        
        blocks = []  # List of (type, data) tuples
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            if not line:
                # Blank line separates blocks
                i += 1
                continue
            
            # Check code block first
            if is_code_block_start(line):
                lines_left = []
                j = i + 1
                while j < len(lines) and not is_code_block_start(lines[j]):
                    lines_left.append(lines[j])
                    j += 1
                # Include closing ```
                if j < len(lines):
                    lines_left.append(lines[j])
                blocks.append(('codeblock', '\n\n'.join(lines_left)))
                i = j + 1 if j < len(lines) else j + 1
                continue
            
            # Check table (must start with | on first line and be consecutive)
            elif is_table_start(line):
                lines_left = []
                j = i + 1
                while j < len(lines):
                    next_line = lines[j]
                    if not next_line:
                        break
                    if not is_table_start(next_line):
                        break
                    lines_left.append(next_line)
                    j += 1
                # Add any continuation lines that are not table header/separator
                k = j + 1 if j < len(lines) else len(lines)
                while k < len(lines) and lines[k].rstrip():
                    if not is_table_start(lines[k]):
                        lines_left.append(lines[k])
                        k += 1
                    else:
                        # Hit a table header/separator again, treat as new block
                        break
                
                blocks.append(('table', '\n\n'.join(lines_left)))
                i = j + 1 if j < len(lines) else j + 1
                continue
            
            # Check heading
            elif is_heading(line):
                level, _ = is_heading(line)
                # Content for heading (without # and whitespace)
                content = line[level:].strip().lstrip()
                
                blocks.append(('heading', {'level': level, 'content': content}))
                i += 1
                continue
            
            # Check list
            elif is_list_item(line):
                lines_left = []
                j = i + 1
                while j < len(lines) and is_list_item(lines[j]) or not lines[j]:
                    if lines[j]:
                        lines_left.append(lines[j])
                    j += 1
                
                # Include empty lines at end of list? No, they separate blocks.
                lines_left = [line for line in lines_left if line]
                blocks.append(('list', '\n\n'.join(lines_left)))
                i = j - 1 if j > i else i + 1
                continue
            
            # Check table more carefully (could be continuation of previous)
            elif is_table_start(line):
                lines_left = []
                k = i
                while k < len(lines):
                    if not lines[k].rstrip():
                        k += 1
                        break
                    if is_table_start(lines[k]):
                        lines_left.append(lines[k])
                        k += 1
                    else:
                        break
                
                blocks.append(('table', '\n\n'.join(lines_left)))
                i = k - 1 + (i if lines[i].strip() and is_table_start(lines[i]) else i + 1)
                continue
            
            # Check for continuation of previous block type or new paragraph
            elif not line:
                pass  # blank line, handled above
            
            else:
                blocks.append(('paragraph', line))
            
            i += 1
        
        if lines and blocks and not blocks[-1][0] == 'paragraph':
            blocks.append(('paragraph', lines[-1] if not any(b[0] in ('heading',) for b in blocks)) else ''))
        
        return blocks
    
    def build_header_path(header_stack: list[str]) -> str:
        if not header_stack:
            return "Root"
        return " > ".join(header_stack)
    
    def chunks(text, max_tokens):
        # Parse blocks
        blocks = parse_blocks(text)
        
        if not blocks:
            return []
        
        chunk_header_paths = ['']  # Current header path for tracking
        
        current_chunk_content = []
        current_chunk_tokens = 0
        result_chunks = []
        current_header_path_parts = []  # Stack of heading levels with text
        
        def start_new_chunk():
            nonlocal current_chunk_content, current_chunk_tokens, result_chunks
            
            if current_chunk_content:
                content_text = '\n\n'.join(current_chunk_content)
                
                header_path = build_header_path(current_header_path_parts)
                
                result_chunks.append({
                    'content': content_text,
                    'header_path': header_path
                })
            
            current_chunk_content = []
            current_chunk_tokens = 0
    
        for block_type, block_data in blocks:
            if block_type == 'heading':
                level = block_data['level']
                content = block_data['content']
                
                # Check if there's already a heading at this or deeper level
                existing_depths = [l for l, _ in current_header_path_parts]
                
                # Update header path based on new heading
                new_header_parts = []
                replace_until_level = level
                while len(new_header_parts) < replace_until_level:
                    if current_header_path_parts and len(current_header_path_parts) > 0:
                        new_header_parts.append(current_header_path_parts.pop(0))
                
                # Replace from this level down
                for l in range(len(current_header_path_parts)):
                    del current_header_path_parts[l]
                while len(current_header_path_parts) < level:
                    current_header_path_parts.append('')
                
                # Build proper header path from parts
                if not current_header_path_parts:
                    header_path = content.strip('# ').strip() or 'Root'
                else:
                    header_path = build_header_path(current_header_path_parts)
                
                chunk_content = f"{content}\n"
                chunk_tokens = tokens(chunk_content)
                
                start_new_chunk()
                current_chunk_content.append(chunk_content)
                current_chunk_tokens += chunk_tokens
                
                # Update header stack with this heading's text
                if len(current_header_path_parts) < level:
                    for _ in range(level - len(current_header_path_parts)):
                        current_header_path_parts.append('')
                
                # Add the content to the path (without #)
                clean_content = content.strip('# ')
                while len(current_header_path_parts) <= level:
                    if current_header_path_parts and current_header_path_parts[-1]:
                        current_header_path_parts.append(clean_content)
                    else:
                        break
                
                # Actually let's rebuild header path from heading levels
                current_header_path_parts = []
                
                # Headings stack tracks levels with their content text
                for lvl in range(level + 1):
                    current_header_path_parts.append('')
                
                if current_header_path_parts and clean_content:
                    current_header_path_parts[-level] = clean_content
            
            elif block_type == 'paragraph':
                paragraph_text = block_data.rstrip() if isinstance(block_data, str) else ''
                if not paragraph_text:
                    continue
                
                test_chunk = current_chunk_content + [f"{paragraph_text}\n"]
                test_tokens = sum(tokens(t) for t in test_chunk) if test_chunk else tokens(paragraph_text)
                
                # Start new chunk if adding this would exceed limit
                if current_chunk_content and current_chunk_tokens + tokens(paragraph_text) > max_tokens:
                    start_new_chunk()
                    current_chunk_tokens = 0
                    current_chunk_content = []
                
                content_str = f"{paragraph_text}\n"
                current_chunk_tokens += tokens(content_str)
                current_chunk_content.append(content_str)
            
            elif block_type == 'list':
                list_text = block_data.rstrip() if isinstance(block_data, str) else ''
                if not list_text:
                    continue
                
                test_chunk = current_chunk_content + [f"{list_text}\n"]
                
                if current_chunk_tokens + tokens(list_text) > max_tokens:
                    start_new_chunk()
                    current_chunk_content = []
                    current_chunk_tokens = 0
                
                content_str = f"{list_text}\n"
                current_chunk_tokens += tokens(content_str)
                current_chunk_content.append(content_str)
            
            elif block_type == 'codeblock':
                code_text = block_data.rstrip() if isinstance(block_data, str) else ''
                if not code_text:
                    continue
                
                test_chunk = current_chunk_content + [f"{code_text}\n"]
                
                if current_chunk_tokens + tokens(code_text) > max_tokens:
                    start_new_chunk()
                    current_chunk_content = []
                    current_chunk_tokens = 0
                
                content_str = f"{code_text}\n"
                current_chunk_tokens += tokens(content_str)
                current_chunk_content.append(content_str)
            
            elif block_type == 'table':
                table_text = block_data.rstrip() if isinstance(block_data, str) else ''
                if not table_text:
                    continue
                
                test_chunk = current_chunk_content + [f"{table_text}\n"]
                
                if current_chunk_tokens + tokens(table_text) > max_tokens:
                    start_new_chunk()
                    current_chunk_content = []
                    current_chunk_tokens = 0
                
                content_str = f"{table_text}\n"
                current_chunk_tokens += tokens(content_str)
                current_chunk_content.append(content_str)
        
        # Final chunk if there's content
        if current_chunk_content:
            content_text = '\n\n'.join(current_chunk_content)
            header_path = build_header_path(current_header_path_parts)
            
            result_chunks.append({
                'content': content_text,
                'header_path': header_path
            })
        
        return result_chunks
    
    # Empty text returns empty list
    if not text.strip():
        return []
    
    return chunks(text, max_tokens)
