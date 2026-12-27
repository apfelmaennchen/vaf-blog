# Tasks for the code bench

Each task is a folder here; the flow *Code bench* takes its name as the
input `task` (`vaf flow run code_bench -i task=<name>`, default chunker).

| File | What it holds |
|---|---|
| `task.json` | `module`: the name the tests import (the model's module is saved under it); `function`: the public function (for metrics); `title`; optional `tests`: the test file, if there is more than one `test_*.py` |
| `TASK.md` | what the model gets: the signature, every rule the tests check, an example with its exact result; it ends asking for the complete module in one python block |
| `test_*.py` | the hidden tests: `test_` functions with plain asserts; the model sees only the failures (name, line, error, the message after an assert) |
| other `.py`, `.json` | data the tests read (copied along), e.g. a large input and its expected result |

To add one: copy `_template/` to a new folder, fill the three files, and
before giving it to a model, check the tests with a solution of your own:
it should pass all of them, a naive one clearly fewer. A large realistic
input with the expected result of your solution (see `chunker/`) finds
more than many small cases. Keep your solution out of this folder: the
flow copies every `.py` here into the test run.

Limits: Python, one module, the standard library (what VAF's Python has),
60 seconds for all tests, no network. The code runs with your rights in a
temporary folder.
