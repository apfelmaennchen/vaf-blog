---
name: Fix code
description: The module again, fixed after tests that failed (the flow code_bench).
input_variables:
  - spec
  - code
  - failures
---

Your module for the specification below failed some tests. Fix it, and
keep what already works. Answer with the complete module again, in one
```python block.

**Failed tests** (name, the line of the test that failed, the error;
for a crash the line of your module where it was raised):

{{ failures }}

**Your module:**

{{ code }}

**The specification:**

{{ spec }}
