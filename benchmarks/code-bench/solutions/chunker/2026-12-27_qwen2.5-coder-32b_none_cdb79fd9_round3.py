def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    def read_blocks(text: str):
        lines = text.splitlines()
        blocks = []
        i = 0
        while i < len(lines):
            line = lines[i].rstrip()
            if not line:
                i += 1
                continue
            if line.startswith('#') and ' ' in line:
                level = line.index(' ')
                blocks.append(('heading', level, line))
                i += 1
            elif line.startswith('```'):
                block = [line]
                i += 1
                while i < len(lines) and not lines[i].rstrip().startswith('```'):
                    block.append(lines[i].rstrip())
                    i += 1
                block.append(lines[i].rstrip())
                blocks.append(('code', block))
                i += 1
            elif line.startswith('|'):
                block = [line]
                i += 1
                while i < len(lines) and lines[i].rstrip().startswith('|'):
                    block.append(lines[i].rstrip())
                    i += 1
                blocks.append(('table', block))
            elif line.startswith('- ') or line.startswith('* ') or (line[0].isdigit() and '. ' in line):
                block = [line]
                i += 1
                while i < len(lines) and (lines[i].rstrip().startswith('- ') or lines[i].rstrip().startswith('* ') or lines[i].startswith(' ')):
                    block.append(lines[i].rstrip())
                    i += 1
                blocks.append(('list', block))
            else:
                block = [line]
                i += 1
                while i < len(lines) and lines[i].rstrip() and not lines[i].startswith('#') and not lines[i].startswith('```') and not lines[i].startswith('|') and not lines[i].startswith('- ') and not lines[i].startswith('* ') and not (lines[i][0].isdigit() and '. ' in lines[i]):
                    block.append(lines[i].rstrip())
                    i += 1
                blocks.append(('paragraph', block))
        return blocks

    def split_block(block):
        if block[0] == 'table':
            header = [block[1][0], block[1][1]]
            rows = block[1][2:]
            pieces = []
            current_piece = list(header)
            for row in rows:
                if tokens('\n'.join(current_piece + [row])) > max_tokens:
                    pieces.append(current_piece)
                    current_piece = list(header)
                current_piece.append(row)
            if current_piece:
                pieces.append(current_piece)
            return [('table', piece) for piece in pieces]
        elif block[0] == 'code':
            lines = block[1]
            pieces = []
            current_piece = [lines[0]]
            for line in lines[1:-1]:
                if tokens('\n'.join(current_piece + [line])) > max_tokens:
                    pieces.append(current_piece)
                    current_piece = []
                current_piece.append(line)
            if current_piece:
                pieces.append(current_piece)
            pieces[-1].append(lines[-1])
            return [('code', piece) for piece in pieces]
        else:
            lines = block[1]
            pieces = []
            current_piece = []
            for line in lines:
                if tokens('\n'.join(current_piece + [line])) > max_tokens:
                    pieces.append(current_piece)
                    current_piece = []
                current_piece.append(line)
            if current_piece:
                pieces.append(current_piece)
            return [(block[0], piece) for piece in pieces]

    blocks = read_blocks(text)
    chunks = []
    current_chunk = []
    current_size = 0
    header_path = ["Root"]

    for block in blocks:
        if block[0] == 'heading':
            level = block[1]
            header_path = header_path[:level]
            header_path.append(block[2][level + 1:])
        split_blocks = split_block(block)
        for split_block in split_blocks:
            block_content = "\n".join(split_block[1])
            block_size = tokens(block_content)
            if current_size + block_size > max_tokens or split_block[0] == 'heading':
                if current_chunk:
                    chunks.append({"content": "\n\n".join(current_chunk), "header_path": " > ".join(header_path)})
                    current_chunk = []
                    current_size = 0
            current_chunk.append(block_content)
            current_size += block_size

    if current_chunk:
        chunks.append({"content": "\n\n".join(current_chunk), "header_path": " > ".join(header_path)})

    return chunks
