"""A large Markdown document for the hidden tests, the same on every
computer (a seeded generator, no file of 2.9 MB in the repository):
400 sections with headings of levels 1 to 4, paragraphs up to 400 words,
lists, tables up to 300 rows and code blocks with # comments."""
import random


def big_document(seed: int = 1, sections: int = 400) -> str:
    r = random.Random(seed)
    out = []
    for s in range(sections):
        out.append("#" * r.randint(1, 4) + f" Section {s}")
        for _ in range(r.randint(1, 6)):
            k = r.random()
            if k < 0.5:
                out.append(" ".join(f"word{r.randint(0, 999)}" for _ in range(r.randint(20, 400))))
            elif k < 0.7:
                out.append("\n".join(f"- item {i} " + "x" * r.randint(5, 60) for i in range(r.randint(2, 30))))
            elif k < 0.85:
                out.append("| a | b |\n|---|---|\n"
                           + "\n".join(f"| r{i} | {'v' * r.randint(5, 80)} |" for i in range(r.randint(3, 300))))
            else:
                out.append("```python\n" + "\n".join(f"# line {i}\nx = {i}" for i in range(r.randint(2, 40))) + "\n```")
    return "\n\n".join(out)
