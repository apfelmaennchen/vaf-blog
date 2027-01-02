# Benchmarks: the evidence behind the posts

Each folder is one benchmark or the evidence of one post: what was run (the files, so it can be run
again), the results as a table, and the run records or reports as they
came out. Not published by Hugo (outside `content/`); posts link here on
GitHub.

| Folder | What it measures |
|---|---|
| [summarize-a-book](summarize-a-book/) | The runs behind "Summarizing a book with a local model": the flow on Frankenstein and Der kranke Hölderlin with four models, the chats with 32k, 128k and no book |
| [from-question-to-dossier](from-question-to-dossier/) | The runs behind "From a question to a dossier": Collect sources on prompts for local models (Synthesize documents to come) |
| [strix-halo-npu](strix-halo-npu/) | Two models at once on a Ryzen AI Max: one on the GPU (Gufo or Ollama) beside one on the NPU (FastFlowLM), against two on the GPU (`vaf bench --together`) |
| [code-bench](code-bench/) | A model writes a Python module for a precise specification; hidden tests check it; the failures go back for up to two more rounds. One folder per task (so far: a Markdown chunker) |
