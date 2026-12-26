import re


def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    def tokens(s: str) -> int:
        return max(1, len(s) // 4)

    heading_re = re.compile(r'^(#{1,6}) ')
    list_re = re.compile(r'^(- |\* |\d+\. )')

    def parse_blocks(text: str) -> list[tuple[str, str]]:
        lines = [line.rstrip() for line in text.split('\n')]
        blocks: list[tuple[str, str]] = []
        i = 0
        n = len(lines)

        while i < n:
            line = lines[i]

            if line == '':
                i += 1
                continue

            # Heading
            m = heading_re.match(line)
            if m:
                blocks.append(('heading', line))
                i += 1
                continue

            # Code block
            if line.startswith('```'):
                block_lines = [line]
                i += 1
                while i < n:
                    block_lines.append(lines[i])
                    if lines[i].startswith('```'):
                        i += 1
                        break
                    i += 1
                blocks.append(('code', '\n'.join(block_lines)))
                continue

            # Table
            if line.startswith('|'):
                block_lines = []
                while i < n and lines[i].startswith('|'):
                    block_lines.append(lines[i])
                    i += 1
                blocks.append(('table', '\n'.join(block_lines)))
                continue

            # List
            if list_re.match(line):
                block_lines = [line]
                i += 1
                while i < n and lines[i] != '':
                    l = lines[i]
                    if list_re.match(l) or l.startswith(' ') or l.startswith('\t'):
                        block_lines.append(l)
                        i += 1
                    else:
                        break
                blocks.append(('list', '\n'.join(block_lines)))
                continue

            # Paragraph
            block_lines = [line]
            i += 1
            while i < n and lines[i] != '':
                l = lines[i]
                if heading_re.match(l):
                    break
                if l.startswith('```'):
                    break
                if l.startswith('|'):
                    break
                if list_re.match(l):
                    break
                block_lines.append(l)
                i += 1
            blocks.append(('paragraph', '\n'.join(block_lines)))

        return blocks

    def split_table(content: str, max_tokens: int) -> list[str]:
        lines = content.split('\n')
        header = lines[0]
        separator = lines[1] if len(lines) > 1 else ''
        data_rows = lines[2:]

        pieces: list[str] = []
        current_rows: list[str] = []

        for row in data_rows:
            test_rows = current_rows + [row]
            candidate = f"{header}\n{separator}\n" + '\n'.join(test_rows)
            if tokens(candidate) <= max_tokens:
                current_rows = test_rows
            else:
                if current_rows:
                    pieces.append(f"{header}\n{separator}\n" + '\n'.join(current_rows))
                current_rows = [row]

        if current_rows:
            pieces.append(f"{header}\n{separator}\n" + '\n'.join(current_rows))

        return pieces

    def split_generic(content: str, max_tokens: int) -> list[str]:
        lines = content.split('\n')
        pieces: list[str] = []
        current_lines: list[str] = []

        for line in lines:
            test_lines = current_lines + [line]
            candidate = '\n'.join(test_lines)
            if tokens(candidate) <= max_tokens:
                current_lines = test_lines
            else:
                if current_lines:
                    pieces.append('\n'.join(current_lines))
                current_lines = [line]

        if current_lines:
            pieces.append('\n'.join(current_lines))

        return pieces

    def split_block(block_type: str, content: str, max_tokens: int) -> list[str]:
        if tokens(content) <= max_tokens:
            return [content]
        if block_type == 'table':
            return split_table(content, max_tokens)
        return split_generic(content, max_tokens)

    # Parse and split
    blocks = parse_blocks(text)
    pieces: list[tuple[str, str]] = []
    for block_type, content in blocks:
        parts = split_block(block_type, content, max_tokens)
        for part in parts:
            pieces.append((block_type, part))

    # Build chunks
    result: list[dict[str, str]] = []
    path: list[tuple[int, str]] = []
    current_chunk: list[tuple[str, str]] = []

    def path_str() -> str:
        if not path:
            return "Root"
        return " > ".join(t for _, t in path)

    def chunk_content() -> str:
        return '\n\n'.join(c for _, c in current_chunk)

    def chunk_size() -> int:
        return tokens(chunk_content())

    def is_heading_only() -> bool:
        return len(current_chunk) == 1 and current_chunk[0][0] == 'heading'

    def finalize() -> None:
        nonlocal current_chunk
        if not current_chunk:
            return
        if is_heading_only():
            current_chunk = []
            return
        result.append({"content": chunk_content(), "header_path": path_str()})
        current_chunk = []

    for ptype, pcontent in pieces:
        if ptype == 'heading':
            finalize()
            # Update path
            level = len(pcontent) - len(pcontent.lstrip('#'))
            text_part = pcontent.lstrip('#').strip()
            path = [(l, t) for l, t in path if l < level]
            path.append((level, text_part))
            current_chunk = [('heading', pcontent)]
        else:
            if not current_chunk:
                current_chunk = [(ptype, pcontent)]
            elif is_heading_only():
                current_chunk.append((ptype, pcontent))
            else:
                # Test if it fits
                saved = list(current_chunk)
                current_chunk.append((ptype, pcontent))
                if chunk_size() <= max_tokens:
                    pass  # fits
                else:
                    current_chunk = saved
                    finalize()
                    current_chunk = [(ptype, pcontent)]

    finalize()
    return result
