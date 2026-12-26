# Task: a Markdown chunker

Write a Python module `chunker.py` with one public function:

```python
def chunk_markdown(text: str, max_tokens: int = 260) -> list[dict[str, str]]:
    ...
```

It splits a Markdown document into chunks for a search index. Each chunk
is a dict with two keys:

- `"content"`: the chunk's text;
- `"header_path"`: the headings the chunk is under, joined with `" > "`
  (e.g. `"Contract > Payment"`), or `"Root"` before the first heading.

Use only the Python standard library.

## Tokens

Sizes are estimated, not counted: `tokens(s) = max(1, len(s) // 4)`.
The size of a chunk is `tokens(content)`.

## Blocks

First read the text as blocks, in order:

- **Heading:** a line that starts with 1 to 6 `#` and a space
  (`## Payment`). Its level is the number of `#`.
- **Code block:** from a line starting with ```` ``` ```` to the next such
  line, both included. Nothing inside it is a heading, a table or a list.
- **Table:** consecutive lines that start with `|`. The first line is the
  header row, the second the separator row (`|---|---|`).
- **List:** consecutive lines that start with `- `, `* ` or a number and
  `. ` (`1. `), together with lines indented under them.
- **Paragraph:** consecutive other non-empty lines.

Blank lines separate blocks and are not part of them. Strip trailing
whitespace from each line.

## Chunks

1. Go through the blocks in order and fill a chunk with **whole blocks**,
   joined with one blank line (`"\n\n"`). Add the next block to the
   current chunk only if the chunk then still has at most `max_tokens`;
   otherwise start a new chunk with it.
2. **A heading always starts a new chunk.** The heading line is the first
   block of that chunk, even when the block after it does not fit beside
   it (then that chunk holds the heading and that block, over the limit).
   Chunks that continue the same section do not repeat it.
3. **The header path** of a chunk is the path at its start: a heading of
   level n replaces the headings of level n and deeper, e.g. `# A`,
   `## B`, `### C`, then `## D` gives `"A > D"`. The `#` signs are not
   part of the path.
4. **A heading alone is no chunk.** When a heading is followed directly
   by another heading (or ends the text), it produces no chunk of its
   own; it still counts for the path of what follows.
5. **A block larger than `max_tokens`** is split into pieces, and the
   pieces then fill chunks like any other block:
   - a table into pieces of whole rows, each piece starting with the
     header row and the separator row, each at most `max_tokens` where
     possible;
   - any other block at its line breaks, each piece at most `max_tokens`;
     a single line longer than that stays one piece.
6. No chunk is empty. The text of every block appears, in order, in
   exactly one chunk (a split table repeats only its header and separator
   rows).

## Example

```python
chunk_markdown("# Contract\n\nIntro text.\n\n## Payment\n\n30 days net.")
```

returns

```python
[
    {"content": "# Contract\n\nIntro text.", "header_path": "Contract"},
    {"content": "## Payment\n\n30 days net.", "header_path": "Contract > Payment"},
]
```

Answer with the complete module in one ```` ```python ```` block.
