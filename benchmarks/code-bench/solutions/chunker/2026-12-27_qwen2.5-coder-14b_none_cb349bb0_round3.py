import re

def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    def split_into_blocks(text: str):
        lines = text.splitlines()
        blocks = []
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            if line.startswith('# '):
                level = line.count('#')
                block = [line]
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('# '):
                    block.append(lines[i].strip())
                    i += 1
                blocks.append(('heading', level, block))
            elif line.startswith('```'):
                end = i + 1
                while end < len(lines) and not lines[end].strip().startswith('```'):
                    end += 1
                end += 1
                blocks.append(('code', 0, lines[i:end]))
                i = end
            elif line.startswith('|'):
                block = [line]
                i += 1
                while i < len(lines) and lines[i].strip().startswith('|'):
                    block.append(lines[i].strip())
                    i += 1
                blocks.append(('table', 0, block))
            elif re.match(r'(- |[*] |\d+\. )', line):
                block = [line]
                i += 1
                while i < len(lines) and lines[i].strip() and lines[i].startswith(' '):
                    block.append(lines[i].strip())
                    i += 1
                blocks.append(('list', 0, block))
            else:
                block = [line]
                i += 1
                while i < len(lines) and lines[i].strip() and not lines[i].startswith('# '):
                    block.append(lines[i].strip())
                    i += 1
                blocks.append(('paragraph', 0, block))
        return blocks

    def split_block(block):
        if block[0] == 'table':
            header = block[2][0]
            separator = block[2][1]
            rows = block[2][2:]
            pieces = []
            current_piece = [header, separator]
            current_size = tokens(header + separator)
            for row in rows:
                row_size = tokens(row)
                if current_size + row_size > max_tokens:
                    pieces.append(current_piece)
                    current_piece = [header, separator, row]
                    current_size = tokens(header + separator + row)
                else:
                    current_piece.append(row)
                    current_size += row_size
            pieces.append(current_piece)
            return [('table', 0, piece) for piece in pieces]
        else:
            content = '\n\n'.join(block[2])
            pieces = []
            current_piece = []
            current_size = 0
            for line in content.split('\n\n'):
                line_size = tokens(line)
                if current_size + line_size > max_tokens:
                    pieces.append(current_piece)
                    current_piece = [line]
                    current_size = tokens(line)
                else:
                    current_piece.append(line)
                    current_size += line_size
            if current_piece:
                pieces.append(current_piece)
            return [(block[0], 0, piece) for piece in pieces]

    def build_chunks(blocks):
        chunks = []
        current_chunk = []
        current_size = 0
        header_path = "Root"
        header_stack = []

        for block in blocks:
            if block[0] == 'heading':
                level = block[1]
                if level <= len(header_stack):
                    header_stack = header_stack[:level-1]
                header_stack.append(block[2][0].strip('# '))
                header_path = " > ".join(header_stack)
                if current_chunk:
                    chunks.append({"content": "\n\n".join(current_chunk), "header_path": header_path})
                    current_chunk = []
                    current_size = 0
                current_chunk.append(block[2][0])
                current_size += tokens(block[2][0])
            else:
                if current_size + tokens("\n\n".join(block[2])) > max_tokens:
                    if current_chunk:
                        chunks.append({"content": "\n\n".join(current_chunk), "header_path": header_path})
                        current_chunk = []
                        current_size = 0
                    current_chunk.append(block[2][0])
                    current_size += tokens(block[2][0])
                else:
                    current_chunk.append("\n\n".join(block[2]))
                    current_size += tokens(block[2][0])

        if current_chunk:
            chunks.append({"content": "\n\n".join(current_chunk), "header_path": header_path})

        return chunks

    blocks = split_into_blocks(text)
    split_blocks = []
    for block in blocks:
        split_blocks.extend(split_block(block))
    chunks = build_chunks(split_blocks)
    return chunks
