# Run record: Synthesize documents

| | |
|---|---|
| Flow | Synthesize documents (`synthesize_documents`) |
| Run | `286a91da-fa4c-458d-82df-af6748e312fd` |
| Status | **completed** |
| Started | 2026-12-28 23:39:45 |
| Last change | 2026-12-28 23:43:19 (3 min 33 s) |
| Session | `flow-synthesize_documents-0a1cdd73` |
| Record made | 2026-12-28 23:48:25 |

## Summary

- 246 step(s), 61 agent call(s) with `gemma4:26b`
- 61 tool call(s), 0 with an approval decision

## Inputs

```json
{
  "folder": "local-prompts",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "pattern": "*"
}
```

## Steps

### 1. `list_docs` · tool · completed · 0.1 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:39:45

Inputs:

```json
{
  "folder": "knowledge/local-prompts",
  "pattern": "*"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:39:45 | `list_files` | {"folder": "knowledge/local-prompts", "pattern": "*"} | not needed | yes | {"folder": "knowledge/local-prompts", "folders": [], "files": [{"path": "knowledge/local-prompts/calebfahlgren-natural-functions.md", "name": "calebfahlgren-natural-functions.md", "size": 3894, "modified": "2026-12-27T11:59:30"}, {"path": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md", "name": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOW… |

Result:

```json
{
  "folder": "knowledge/local-prompts",
  "folders": [],
  "files": [
    {
      "path": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
      "name": "calebfahlgren-natural-functions.md",
      "size": 3894,
      "modified": "2026-12-27T11:59:30"
    },
    {
      "path": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
      "name": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
      "size": 15768,
      "modified": "2026-12-27T11:59:34"
    },
    {
      "path": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
      "name": "Function Calling - Mistral documentation.md",
      "size": 18273,
      "modified": "2026-12-27T11:59:29"
    },
    {
      "path": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
      "name": "Function calling and structured JSON outputs with Ollama.md",
      "size": 8081,
      "modified": "2026-12-27T11:59:35"
    },
    {
      "path": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
      "name": "Function calling and tool use with Gemma 4 - Gemma Docs.md",
      "size": 20251,
      "modified": "2026-12-27T11:59:22"
    },
    {
      "path": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
      "name": "Function calling with Gemma3 using Ollama.md",
      "size": 7552,
      "modified": "2026-12-27T11:59:21"
    },
    {
      "path": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
      "name": "Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
      "size": 6496,
      "modified": "2026-12-27T11:59:31"
    },
    {
      "path": "knowledge/local-prompts/functiongemma.md",
      "name": "functiongemma.md",
      "size": 5435,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
      "name": "Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
      "size": 8589,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
      "name": "Gemma 3- Multi-Function Calling Simplified.md",
      "size": 15475,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
      "name": "GitHub - jeaneigsi-finetune_tool_calling.md",
      "size": 28005,
      "modified": "2026-12-27T11:59:26"
    },
    {
      "path": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
      "name": "google-functiongemma-270m-it · Hugging Face.md",
      "size": 21898,

… (3,157 more characters)
```

### 2. `paths` · script · completed · 0.0 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:39:45

Inputs:

```json
{
  "files": [
    {
      "path": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
      "name": "calebfahlgren-natural-functions.md",
      "size": 3894,
      "modified": "2026-12-27T11:59:30"
    },
    {
      "path": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
      "name": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
      "size": 15768,
      "modified": "2026-12-27T11:59:34"
    },
    {
      "path": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
      "name": "Function Calling - Mistral documentation.md",
      "size": 18273,
      "modified": "2026-12-27T11:59:29"
    },
    {
      "path": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
      "name": "Function calling and structured JSON outputs with Ollama.md",
      "size": 8081,
      "modified": "2026-12-27T11:59:35"
    },
    {
      "path": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
      "name": "Function calling and tool use with Gemma 4 - Gemma Docs.md",
      "size": 20251,
      "modified": "2026-12-27T11:59:22"
    },
    {
      "path": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
      "name": "Function calling with Gemma3 using Ollama.md",
      "size": 7552,
      "modified": "2026-12-27T11:59:21"
    },
    {
      "path": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
      "name": "Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
      "size": 6496,
      "modified": "2026-12-27T11:59:31"
    },
    {
      "path": "knowledge/local-prompts/functiongemma.md",
      "name": "functiongemma.md",
      "size": 5435,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
      "name": "Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
      "size": 8589,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
      "name": "Gemma 3- Multi-Function Calling Simplified.md",
      "size": 15475,
      "modified": "2026-12-27T11:59:25"
    },
    {
      "path": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
      "name": "GitHub - jeaneigsi-finetune_tool_calling.md",
      "size": 28005,
      "modified": "2026-12-27T11:59:26"
    },
    {
      "path": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
      "name": "google-functiongemma-270m-it · Hugging Face.md",
      "size": 21898,
      "modified": "2026-12-27T11:59:23"
    },
    {
   
… (3,079 more characters)
```

Result:

```json
[
  "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "knowledge/local-prompts/functiongemma.md",
  "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md"
]
```

### 3. `summarize` · loop · completed · 3 min 07 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:42:52

### 4. `summarize[0].one` · flow · completed · 20.3 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "file": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/calebfahlgren-natural-functions.md

## In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

## Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

## Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.
```

### 5. `summarize[0].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:39:45

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:39:45 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/calebfahlgren-natural-functions.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/calebfahlgren-natural-functions.md", "total_chunks": 5, "sections": [ { "header": "calebfahlgren/natural-functions", "first_chunk": 1145, "last_chunk": 1149, "chunk_count": 5 } ], "windows": [ { "title": "calebfahlgren/natural-functions", "headers": [ "calebfahlgren/natural-functions" ], "first_chunk": 1145, "last_chunk": 1149, "chunk_count": 5 } ] } </external_data> |

Result:

```json
{
  "file_path": "local-prompts/calebfahlgren-natural-functions.md",
  "total_chunks": 5,
  "sections": [
    {
      "header": "calebfahlgren/natural-functions",
      "first_chunk": 1145,
      "last_chunk": 1149,
      "chunk_count": 5
    }
  ],
  "windows": [
    {
      "title": "calebfahlgren/natural-functions",
      "headers": [
        "calebfahlgren/natural-functions"
      ],
      "first_chunk": 1145,
      "last_chunk": 1149,
      "chunk_count": 5
    }
  ]
}
```

### 6. `summarize[0].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:39:45

Inputs:

```json
{
  "windows": [
    {
      "title": "calebfahlgren/natural-functions",
      "headers": [
        "calebfahlgren/natural-functions"
      ],
      "first_chunk": 1145,
      "last_chunk": 1149,
      "chunk_count": 5
    }
  ]
}
```

Result:

```json
[
  {
    "title": "calebfahlgren/natural-functions",
    "headers": [
      "calebfahlgren/natural-functions"
    ],
    "first_chunk": 1145,
    "last_chunk": 1149,
    "chunk_count": 5
  }
]
```

### 7. `summarize[0].one.parts` · loop · completed · 18.4 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:40:04

### 8. `summarize[0].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:39:45

Inputs:

```json
{
  "first_chunk": 1145,
  "last_chunk": 1149
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:39:45 | `knowledge_fetch_chunks` | {"first_chunk": 1145, "last_chunk": 1149} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/calebfahlgren-natural-functions.md: chunks 1145-1149 (5) === ## calebfahlgren/natural-functions # calebfahlgren/natural-functions Source: https://ollama.com/calebfahlgren/natural-functions, retrieved 2026-12-27 5,917 Downloads Updated 2 years ago ollama run calebfahlgren/natural-functions Name 7 models natural-functions:latest 4.1GB · 32K context window · Text · 2 years ago natural-functions:pizza 4.1GB · 32K context window · Text … |

Result:

```text
=== local-prompts/calebfahlgren-natural-functions.md: chunks 1145-1149 (5) ===


## calebfahlgren/natural-functions

# calebfahlgren/natural-functions

Source: https://ollama.com/calebfahlgren/natural-functions, retrieved 2026-12-27

5,917 Downloads Updated 2 years ago

ollama run calebfahlgren/natural-functions

Name

7 models

natural-functions:latest

4.1GB · 32K context window · Text · 2 years ago

natural-functions:pizza

4.1GB · 32K context window · Text · 2 years ago

natural-functions:Q4_0

4.1GB · 32K context window · Text · 2 years ago

natural-functions:Q4_K_M

4.4GB · 32K context window · Text · 2 years ago

natural-functions:Q5_K_M

5.1GB · 32K context window · Text · 2 years ago

natural-functions:Q6_K

5.9GB · 32K context window · Text · 2 years ago

natural-functions:Q8_0

7.7GB · 32K context window · Text · 2 years ago

**HuggingFace**
**HuggingFace GGUF**
**Demo Notebook**

ollama run calebfahlgren/natural-functions:pizza


>>> what is your job?
I am an AI-powered personal assistant. My primary function is to assist you with various tasks, such as ordering a pizza with custom toppings
>>> what is quantization?
Quantization is the process of approximating a set of data with a smaller set. In machine learning, quantization is often used to reduce the memory requirements and computational complexity of deep neural 
networks by mapping floating-point numbers to integer representations
>>> can you order me a pizza?
Of course! I can help you order a pizza with custom toppings. Could you please provide me with the size, type of crust, list of toppings, and the delivery address?
>>> order me a large pepperoni, thin crust and send it to 12345 E Texas, Dallas TX
<functioncall> {"name": "order_pizza", "arguments": '{"size": "large", "crust": "thin", "toppings": ["pepperoni"], "delivery_address": "12345 E Texas, Dallas TX"}'}
>>> {"pizza_order": {"estimated_delivery": "12:30pm", "status": "success"}
Your pizza has been successfully ordered and is expected to be delivered by 12:30pm


You can set the system prompt with `/set system` with your function definitions.

>>> /set system """
... You are a helpful assistant with access to the following functions. Use them if required - 
... {
...     "name": "order_pizza",
...     "description": "Order a pizza with custom toppings",
...     "parameters": {
...         "type": "object",
...         "properties": {
...             "size": {
...                 "type": "string",
...                 "description": "Size of the pizza (small, medium, large)"
...             },
...             "crust": {
...                 "type": "string",
...                 "description": "Type of crust (thin, regular, thick)"
...             },
...             "toppings": {
...                 "type": "array",
...                 "items": {
...                     "type": "string"
...                 },
...                 "description": "List of toppings for the pizza"
...             },
...             "delivery_add
… (964 more characters)
```

### 9. `summarize[0].one.parts[0].summary` · agent · completed · 18.4 s

- Started 2026-12-28 23:39:45, ended 2026-12-28 23:40:03

Inputs:

```json
{
  "document": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "section": "calebfahlgren/natural-functions",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/calebfahlgren-natural-functions.md: chunks 1145-1149 (5) ===\n\n\n## calebfahlgren/natural-functions\n\n# calebfahlgren/natural-functions\n\nSource: https://ollama.com/calebfahlgren/natural-functions, retrieved 2026-12-27\n\n5,917 Downloads Updated 2 years ago\n\nollama run calebfahlgren/natural-functions\n\nName\n\n7 models\n\nnatural-functions:latest\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:pizza\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q4_0\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q4_K_M\n\n4.4GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q5_K_M\n\n5.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q6_K\n\n5.9GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q8_0\n\n7.7GB · 32K context window · Text · 2 years ago\n\n**HuggingFace**\n**HuggingFace GGUF**\n**Demo Notebook**\n\nollama run calebfahlgren/natural-functions:pizza\n\n\n>>> what is your job?\nI am an AI-powered personal assistant. My primary function is to assist you with various tasks, such as ordering a pizza with custom toppings\n>>> what is quantization?\nQuantization is the process of approximating a set of data with a smaller set. In machine learning, quantization is often used to reduce the memory requirements and computational complexity of deep neural \nnetworks by mapping floating-point numbers to integer representations\n>>> can you order me a pizza?\nOf course! I can help you order a pizza with custom toppings. Could you please provide me with the size, type of crust, list of toppings, and the delivery address?\n>>> order me a large pepperoni, thin crust and send it to 12345 E Texas, Dallas TX\n<functioncall> {\"name\": \"order_pizza\", \"arguments\": '{\"size\": \"large\", \"crust\": \"thin\", \"toppings\": [\"pepperoni\"], \"delivery_address\": \"12345 E Texas, Dallas TX\"}'}\n>>> {\"pizza_order\": {\"estimated_delivery\": \"12:30pm\", \"status\": \"success\"}\nYour pizza has been successfully ordered and is expected to be delivered by 12:30pm\n\n\nYou can set the system prompt with `/set system` with your function definitions.\n\n>>> /set system \"\"\"\n... You are a helpful assistant with access to the following functions. Use them if required - \n... {\n...     \"name\": \"order_pizza\",\n...     \"description\": \"Order a pizza with custom toppings\",\n...     \"parameters\": {\n...         \"type\": \"object\",\n...         \"properties\": {\n...             \"size\": {\n...                 \"type\": \"string\",\n...                 \"description\": \"Size of the pizza (small, medium, large)\"\n...             },\n...             \"crust\": {\n...        
… (1,487 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,547 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_0/parts_0`
- Speed: prefill 1,177 tokens/s (1.3 s), generation 48.5 tokens/s (0.1 s), model load 16.4 s
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/calebfahlgren-natural-functions.md** (calebfahlgren/natural-functions), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/calebfahlgren-natural-functions.md: chunks 1145-1149 (5) ===


## calebfahlgren/natural-functions

# calebfahlgren/natural-functions

Source: https://ollama.com/calebfahlgren/natural-functions, retrieved 2026-12-27

5,917 Downloads Updated 2 years ago

ollama run calebfahlgren/natural-functions

Name

7 models

natural-functions:latest

4.1GB · 32K context window · Text · 2 years ago

natural-functions:pizza

4.1GB · 32K context window · Text · 2 years ago

natural-functions:Q4_0

4.1GB · 32K context window · Text · 2 years ago

natural-functions:Q4_K_M

4.4GB · 32K context window · Text · 2 years ago

natural-functions:Q5_K_M

5.1GB · 32K context window · Text · 2 years ago

natural-functions:Q6_K

5.9GB · 32K context window · Text · 2 years ago

natural-functions:Q8_0

7.7GB · 32K context window · Text · 2 years ago

**HuggingFace**
**HuggingFace GGUF**
**Demo Notebook**

ollama run calebfahlgren/natural-functions:pizza


>>> what is your job?
I am an AI-powered personal assistant. My primary function is to assist you with various tasks, such as ordering a pizza with custom toppings
>>> what is quantization?
Quantization is the process of approximating a set of data with a smaller set. In machine learning, quantization is often used to reduce the memory requirements and computational complexity of deep neural 
networks by mapping floating-point numbers to integer representations
>>> can you order me a pizza?
Of course! I can help you order a pizza with custom toppings. Could you please provide me with the size, type of crust, list of toppings, and the delivery address?
>>> order me a large pepperoni, thin crust and send it to 12345 E Texas, Dallas TX
<functioncall> {"name": "order_pizza", "arguments": '{"size": "large", "crust": "thin", "toppings": ["pepperoni"], "delivery_address": "12345 E Texas, Dallas TX"}'}
>>> {"pizza_order": {"estimated_delivery": "12:30pm", "status": "success"}
Your pizza has been successfully ordered and is expected to be delivered by 12:30pm


You can set the system prompt with `/set system` with your function definitions.

>>> /set system """
... You are a helpful assistant with access to the following functions. Use them if required - 
... {
...     "name": "order_pizza",
...     "description": "Order a pizza with custom toppings",
...     "parameters": {
...         "type": "object",
...         "properties": {
...             "size": {
...                 "type": "string",
...                 "description": "Size of the pizza (small, medium, large)"
...             },
...             "crust": {
...                 "type": "string",
...                 "description": "Type of crust (thin, regular, thick)"
...             },
...             "toppings": {
...                 "type": "array",
...                 "items": {
...                     "type": "string"
...                 },
...                 "description": "List of toppings for the pizza"
...             },
...             "delivery_address": {
...                 "type": "string",
...                 "description": "Address where the pizza should be delivered"
...             }
...         },
...         "required": [
...             "size",
...             "crust",
...             "toppings",
...             "delivery_address"
...         ]
...     }
... }  
... """


>>> can you send a small cheese pizza to 444566 Oregon Ave, Nashville Tennessee. 
Thin crust?
<functioncall> {"name": "order_pizza", "arguments": '{"size": "small", "crust": "thin", "toppings": [], "delivery_address": "444566 Oregon Ave, Nashville Tennessee"}'}
>>> {"error" :"The address needs a valid zipcode, please fix it"}
I'm sorry, but I need a valid zip code to place your order. Please provide the correct zip code. Thank you!
>>> 323045
<functioncall> {"name": "order_pizza", "arguments": '{"size": "small", "crust": "thin", "toppings": [], "delivery_address": "444566 Oregon Ave, Nashville Tennessee, 323045"}'}
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 10. `summarize[0].one.joined` · script · completed · 0.1 s

- Started 2026-12-28 23:40:04, ended 2026-12-28 23:40:04

Inputs:

```json
{
  "windows": [
    {
      "title": "calebfahlgren/natural-functions",
      "headers": [
        "calebfahlgren/natural-functions"
      ],
      "first_chunk": 1145,
      "last_chunk": 1149,
      "chunk_count": 5
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## calebfahlgren/natural-functions

Nothing on the focus.
```

### 11. `summarize[0].one.overview` · agent · completed · 1.7 s

- Started 2026-12-28 23:40:04, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "document": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## calebfahlgren/natural-functions\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 498 tokens in, 98 out, session `flow-synthesize_documents-0a1cdd73/summarize_0`
- Speed: prefill 1,371 tokens/s (0.4 s), generation 86.8 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/calebfahlgren-natural-functions.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## calebfahlgren/natural-functions

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

## Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

## Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

## Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

## Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.
```

### 12. `summarize[0].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "document": "knowledge/local-prompts/calebfahlgren-natural-functions.md",
  "overview": "## In short\nThe document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.\n\n## Key points\n* Nothing on the focus. [calebfahlgren/natural-functions]\n\n## Open questions or gaps\nThe document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## calebfahlgren/natural-functions\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/calebfahlgren-natural-functions.md

## In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

## Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

## Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.
```

### 13. `summarize[1].one` · flow · completed · 6.7 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "file": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md

## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

## Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

## Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.
```

### 14. `summarize[1].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:05 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md", "total_chunks": 23, "sections": [ { "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS", "first_chunk": 875, "last_chunk": 875, "chunk_count": 1 }, { "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into S… |

Result:

```json
{
  "file_path": "local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "total_chunks": 23,
  "sections": [
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
      "first_chunk": 875,
      "last_chunk": 875,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
      "first_chunk": 876,
      "last_chunk": 876,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents",
      "first_chunk": 877,
      "last_chunk": 877,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving",
      "first_chunk": 878,
      "last_chunk": 878,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump",
      "first_chunk": 879,
      "last_chunk": 880,
      "chunk_count": 2
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 2. Complete Knowledge Pipeline Architecture",
      "first_chunk": 881,
      "last_chunk": 884,
      "chunk_count": 4
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 3. Step 1: Local LLM REST API Streaming Client",
      "first_chunk": 885,
      "last_chunk": 886,
      "chunk_count": 2
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt",
      "first_chunk": 887,
      "last_chunk": 888,
      "chunk_count": 2
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens",
      "first_chunk": 889,
      "last_chunk": 889,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 6. Step 4: AST Syntax Validation for Code Blocks",
      "first_chunk": 890,
      "last_chunk": 890,
      "chunk_count": 1
    },
    {
      "header": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine",
      "first_chunk": 891,
      "last_chunk": 891,
      "chunk_count": 1
    },
    {
     
… (4,812 more characters)
```

### 15. `summarize[1].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "windows": [
    {
      "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)",
      "headers": [
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 2. Complete Knowledge Pipeline Architecture",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 3. Step 1: Local LLM REST API Streaming Client",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 6. Step 4: AST Syntax Validation for Code Blocks",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine"
      ],
      "first_chunk": 875,
      "last_chunk": 891,
      "chunk_count": 17
    },
    {
      "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)",
      "headers": [
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q
… (502 more characters)
```

Result:

```json
[
  {
    "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)",
    "headers": [
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 2. Complete Knowledge Pipeline Architecture",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 3. Step 1: Local LLM REST API Streaming Client",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 6. Step 4: AST Syntax Validation for Code Blocks",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine"
    ],
    "first_chunk": 875,
    "last_chunk": 891,
    "chunk_count": 17
  },
  {
    "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)",
    "headers": [
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline",
      "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 10. Production Troubleshooting Checklist: Top 5 Edge C
… (419 more characters)
```

### 16. `summarize[1].one.parts` · loop · completed · 4.5 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:10

### 17. `summarize[1].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:05

Inputs:

```json
{
  "first_chunk": 875,
  "last_chunk": 891
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:05 | `knowledge_fetch_chunks` | {"first_chunk": 875, "last_chunk": 891} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 875-891 (17) === ## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS # Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS Source: https://minoworks.net/en/designing-a-markdown-pipeline-… |

Result:

```text
=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 875-891 (17) ===


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS

# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS

Source: https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/, retrieved 2026-12-27


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

A step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents

### Table of Contents

- 1. Limitations and Anti-Patterns of Raw Chat Archiving
- 2. Complete Knowledge Pipeline Architecture
- 3. Step 1: Local LLM REST API Streaming Client
- 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt
- 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens
- 6. Step 4: AST Syntax Validation for Code Blocks
- 7. Step 5: Standard Markdown & Metadata Rendering Engine
- 8. End-to-End Pipeline Integration Code
- 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline
- 10. Production Troubleshooting Checklist: Top 5 Edge Cases
- 11. Real-Time Knowledge Engine in Swiftalk
- 12. Summary and Enterprise Platform Implementation


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving

## 1. Limitations and Anti-Patterns of Raw Chat Archiving

To prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.

However, the moment debugging concludes, the terminal window closes, and solutions achieved through dozens of iterations evaporate. When a teammate encounters the exact same error, they start from scratch, repeating prompts and burning valuable engineering hours.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump

#### [Anti-Pattern] Unstructured Raw Chat Dump

Archiving message arrays directly without filtering preserves conversational noise and intermediate broken code, degrading team readability and search accuracy
… (10,843 more characters)
```

### 18. `summarize[1].one.parts[0].summary` · agent · completed · 3.1 s

- Started 2026-12-28 23:40:05, ended 2026-12-28 23:40:09

Inputs:

```json
{
  "document": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "section": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 875-891 (17) ===\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS\n\n# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS\n\nSource: https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/, retrieved 2026-12-27\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts\n\n# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts\n\nA step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents\n\n### Table of Contents\n\n- 1. Limitations and Anti-Patterns of Raw Chat Archiving\n- 2. Complete Knowledge Pipeline Architecture\n- 3. Step 1: Local LLM REST API Streaming Client\n- 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt\n- 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens\n- 6. Step 4: AST Syntax Validation for Code Blocks\n- 7. Step 5: Standard Markdown & Metadata Rendering Engine\n- 8. End-to-End Pipeline Integration Code\n- 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline\n- 10. Production Troubleshooting Checklist: Top 5 Edge Cases\n- 11. Real-Time Knowledge Engine in Swiftalk\n- 12. Summary and Enterprise Platform Implementation\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving\n\n## 1. Limitations and Anti-Patterns of Raw Chat Archiving\n\nTo prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.\n\nHowever, the moment debugging concludes, the 
… (11,703 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,771 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_1/parts_0`
- Speed: prefill 1,443 tokens/s (2.6 s), generation 77.5 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md** (Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 875-891 (17) ===


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS

# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS

Source: https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/, retrieved 2026-12-27


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

A step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents

### Table of Contents

- 1. Limitations and Anti-Patterns of Raw Chat Archiving
- 2. Complete Knowledge Pipeline Architecture
- 3. Step 1: Local LLM REST API Streaming Client
- 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt
- 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens
- 6. Step 4: AST Syntax Validation for Code Blocks
- 7. Step 5: Standard Markdown & Metadata Rendering Engine
- 8. End-to-End Pipeline Integration Code
- 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline
- 10. Production Troubleshooting Checklist: Top 5 Edge Cases
- 11. Real-Time Knowledge Engine in Swiftalk
- 12. Summary and Enterprise Platform Implementation


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving

## 1. Limitations and Anti-Patterns of Raw Chat Archiving

To prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.

However, the moment debugging concludes, the terminal window closes, and solutions achieved through dozens of iterations evaporate. When a teammate encounters the exact same error, they start from scratch, repeating prompts and burning valuable engineering hours.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump

#### [Anti-Pattern] Unstructured Raw Chat Dump

Archiving message arrays directly without filtering preserves conversational noise and intermediate broken code, degrading team readability and search accuracy.

// [Anti-Pattern] Typical Unstructured Chat Dump Data Structure { "session_id": "session-1029", "messages": [ {"role": "user", "content": "Why is Task cancellation failing in SwiftUI?"}, {"role": "assistant", "content": "Could you provide your view implementation?"}, {"role": "user", "content": "Here: .onAppear { Task { try? await doWork() } }"}, {"role": "assistant", "content": "Cancellation logic is missing in onDisappear..."}, {"role": "user", "content": "It still crashes with thread violation."}, {"role": "assistant", "content": "Apologies. That is a MainActor isolation violation..."} ] }

- **Excessive Search Friction**: Search queries surface entire transcripts, forcing developers to scroll through dozens of conversational turns to pinpoint the fix.
- **Exposure of Buggy Intermediate Snippets**: Flawed early suggestions remain visible, creating risks of secondary defects when colleagues copy them.
- **Internal Secret Leakage**: Private IP ranges, staging endpoints, and authentication keys typed during debugging risk public exposure.
- **Degraded Search Engine Indexing (SEO)**: Colloquial dialogue lacks semantic structure, triggering spam filters on search crawlers.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 2. Complete Knowledge Pipeline Architecture

## 2. Complete Knowledge Pipeline Architecture

Our pipeline executes asynchronously without interrupting live interactions between developers and local models, triggering seamlessly upon session completion or user export.

+-------------------------------------------------------------------------+
|                          1. Developer Chat Session                      |
|  [User Prompt] <======> [Local LLM: Ollama / Llama.cpp / MLX Engine]   |
+------------
… (9,050 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 19. `summarize[1].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:09, ended 2026-12-28 23:40:09

Inputs:

```json
{
  "first_chunk": 892,
  "last_chunk": 897
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:09 | `knowledge_fetch_chunks` | {"first_chunk": 892, "last_chunk": 897} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 892-897 (6) === ## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code ## 8. End-to-End Pipeline Integration Code This unified orchestrator connects sanitization, extraction, AST validation, and markdown compilation into… |

Result:

```text
=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 892-897 (6) ===


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code

## 8. End-to-End Pipeline Integration Code

This unified orchestrator connects sanitization, extraction, AST validation, and markdown compilation into a single sub-3-second invocation.

export async function convertChatSessionToPost(rawMessages: ChatMessage[], authorName: string) { if (rawMessages.length < 2) return { success: false, error: 'Insufficient chat data' }; // 1. Sanitize raw transcript const sanitized = rawMessages.map(m => `${m.role}: ${SecretSanitizer.sanitize(m.content)}`).join('\n'); // 2. Structured LLM extraction const llm = new LocalLLMClient(); const jsonStr = await llm.executeStructured(`Extract core technical knowledge:\n${sanitized}`, TechnicalPostSchema); const postData: PostPayload = JSON.parse(jsonStr); // 3. Validate code snippet const validation = CodeBlockValidator.validate(postData.solutionCode, postData.codeLanguage); if (!validation.isValid) return { success: false, error: validation.error }; postData.solutionCode = validation.normalizedCode; const markdown = MarkdownPostRenderer.render(postData, authorName); return { success: true, markdownContent: markdown }; }


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline

## 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline

| Metric | Manual Documentation (As-Is) | Automated Pipeline (To-Be) | Engineering Value | 
|---|---|---|---|
| Documentation Time per Fix | 25 – 40 minutes | 2.8 seconds (1-Click) | >99% Time Reduction | 
| Knowledge Capture Rate | <10% (Skipped) | >85% (Frictionless) | 8.5x Asset Growth | 
| Secret Leakage Risk | High (Human oversight) | 0% (Regex sanitizer) | Zero Incidents | 
| Code Syntax Errors | ~15% (Unfinished snippets) | <1% (AST verified) | 98% Execution Pass | 
| Search Time for Repeat Bugs | ~20 minutes | <3 minutes (Semantic TOC) | 80% Faster Resolution |


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 10. Production Troubleshooting Checklist: Top 5 Edge Cases

## 10. Production Troubleshooting Checklist: Top 5 Edge Cases

- **☑ 1. Unresolved Sessions**: If debugging concludes without a fix, set- `unresolved: true`to publish as a community question.
- **☑ 2. 8k Context Overflow**: Apply a sliding window preserving the initial problem setup and final resolution steps.
- **☑ 3. Full-Stack Polyglot Code**: Expand- `solutionCode`into an array of file objects with explicit paths.
- **☑ 4. Local GPU OOM**: Implement exponential backoff and buffer raw transcripts on local NVMe disk.
- **☑ 5. Backtick Collisions**: Wrap outer markdown code fences in 
… (1,665 more characters)
```

### 20. `summarize[1].one.parts[1].summary` · agent · completed · 1.4 s

- Started 2026-12-28 23:40:09, ended 2026-12-28 23:40:10

Inputs:

```json
{
  "document": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "section": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 892-897 (6) ===\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code\n\n## 8. End-to-End Pipeline Integration Code\n\nThis unified orchestrator connects sanitization, extraction, AST validation, and markdown compilation into a single sub-3-second invocation.\n\nexport async function convertChatSessionToPost(rawMessages: ChatMessage[], authorName: string) { if (rawMessages.length < 2) return { success: false, error: 'Insufficient chat data' }; // 1. Sanitize raw transcript const sanitized = rawMessages.map(m => `${m.role}: ${SecretSanitizer.sanitize(m.content)}`).join('\\n'); // 2. Structured LLM extraction const llm = new LocalLLMClient(); const jsonStr = await llm.executeStructured(`Extract core technical knowledge:\\n${sanitized}`, TechnicalPostSchema); const postData: PostPayload = JSON.parse(jsonStr); // 3. Validate code snippet const validation = CodeBlockValidator.validate(postData.solutionCode, postData.codeLanguage); if (!validation.isValid) return { success: false, error: validation.error }; postData.solutionCode = validation.normalizedCode; const markdown = MarkdownPostRenderer.render(postData, authorName); return { success: true, markdownContent: markdown }; }\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline\n\n## 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline\n\n| Metric | Manual Documentation (As-Is) | Automated Pipeline (To-Be) | Engineering Value | \n|---|---|---|---|\n| Documentation Time per Fix | 25 – 40 minutes | 2.8 seconds (1-Click) | >99% Time Reduction | \n| Knowledge Capture Rate | <10% (Skipped) | >85% (Frictionless) | 8.5x Asset Growth | \n| Secret Leakage Risk | High (Human oversight) | 0% (Regex sanitizer) | Zero Incidents | \n| Code Syntax Errors | ~15% (Unfinished snippets) | <1% (AST verified) | 98% Execution Pass | \n| Search Time for Repeat Bugs | ~20 minutes | <3 minutes (Semantic TOC) | 80% Faster Resolution |\n\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Po
… (2,365 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,572 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_1/parts_1`
- Speed: prefill 1,340 tokens/s (1.2 s), generation 80.1 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md** (Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md: chunks 892-897 (6) ===


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code

## 8. End-to-End Pipeline Integration Code

This unified orchestrator connects sanitization, extraction, AST validation, and markdown compilation into a single sub-3-second invocation.

export async function convertChatSessionToPost(rawMessages: ChatMessage[], authorName: string) { if (rawMessages.length < 2) return { success: false, error: 'Insufficient chat data' }; // 1. Sanitize raw transcript const sanitized = rawMessages.map(m => `${m.role}: ${SecretSanitizer.sanitize(m.content)}`).join('\n'); // 2. Structured LLM extraction const llm = new LocalLLMClient(); const jsonStr = await llm.executeStructured(`Extract core technical knowledge:\n${sanitized}`, TechnicalPostSchema); const postData: PostPayload = JSON.parse(jsonStr); // 3. Validate code snippet const validation = CodeBlockValidator.validate(postData.solutionCode, postData.codeLanguage); if (!validation.isValid) return { success: false, error: validation.error }; postData.solutionCode = validation.normalizedCode; const markdown = MarkdownPostRenderer.render(postData, authorName); return { success: true, markdownContent: markdown }; }


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline

## 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline

| Metric | Manual Documentation (As-Is) | Automated Pipeline (To-Be) | Engineering Value | 
|---|---|---|---|
| Documentation Time per Fix | 25 – 40 minutes | 2.8 seconds (1-Click) | >99% Time Reduction | 
| Knowledge Capture Rate | <10% (Skipped) | >85% (Frictionless) | 8.5x Asset Growth | 
| Secret Leakage Risk | High (Human oversight) | 0% (Regex sanitizer) | Zero Incidents | 
| Code Syntax Errors | ~15% (Unfinished snippets) | <1% (AST verified) | 98% Execution Pass | 
| Search Time for Repeat Bugs | ~20 minutes | <3 minutes (Semantic TOC) | 80% Faster Resolution |


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 10. Production Troubleshooting Checklist: Top 5 Edge Cases

## 10. Production Troubleshooting Checklist: Top 5 Edge Cases

- **☑ 1. Unresolved Sessions**: If debugging concludes without a fix, set- `unresolved: true`to publish as a community question.
- **☑ 2. 8k Context Overflow**: Apply a sliding window preserving the initial problem setup and final resolution steps.
- **☑ 3. Full-Stack Polyglot Code**: Expand- `solutionCode`into an array of file objects with explicit paths.
- **☑ 4. Local GPU OOM**: Implement exponential backoff and buffer raw transcripts on local NVMe disk.
- **☑ 5. Backtick Collisions**: Wrap outer markdown code fences in four tildes (- ``) to prevent layout disruption.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 11. Real-Time Knowledge Engine in Swiftalk

## 11. Real-Time Knowledge Engine in Swiftalk

  Minoworks engineered **Swiftalk** to bridge interactive developer chat with structured community documentation.


When engineers resolve complex framework obstacles with the AI assistant, the session can be promoted into a verified public Q&A article with a single click, earning rewards and building institutional memory.

**Private On-Device & Local Integration**: Strict confidentiality for proprietary codebases.

•

**Autonomous Knowledge Synthesis**: Ephemeral sessions transformed into indexed technical assets in seconds.

•

**Developer Contribution Rewards**: Incentivized sharing advancing team-wide best practices.


## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure

## Deploy Swiftalk AI Developer Community & Knowledge Infrastructure

Knowledge trapped in individual memory is an organizational liability. Maximize engineering velocity by deploying Swiftalk’s pre-built local LLM integration and real-time knowledge curation architecture today.

- **Developer-Centric AI Chat**: Flexible hybrid connectivity across private local models and modern cloud APIs.
- **1-Click Q&A Publishing**: Messy troubleshooting chats instantly elevated into readable technical guides.
- **Full Enterprise Customization**: Native SSO, Slack/Teams webhooks, and private infrastructure deployments.
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 21. `summarize[1].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:10, ended 2026-12-28 23:40:10

Inputs:

```json
{
  "windows": [
    {
      "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)",
      "headers": [
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Table of Contents",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 1. Limitations and Anti-Patterns of Raw Chat Archiving > [Anti-Pattern] Unstructured Raw Chat Dump",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 2. Complete Knowledge Pipeline Architecture",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 3. Step 1: Local LLM REST API Streaming Client",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 6. Step 4: AST Syntax Validation for Code Blocks",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine"
      ],
      "first_chunk": 875,
      "last_chunk": 891,
      "chunk_count": 17
    },
    {
      "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)",
      "headers": [
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline",
        "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q
… (581 more characters)
```

Result:

```text
## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)

Nothing on the focus.

## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)

Nothing on the focus.
```

### 22. `summarize[1].one.overview` · agent · completed · 2.1 s

- Started 2026-12-28 23:40:10, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "document": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)\n\nNothing on the focus.\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 637 tokens in, 118 out, session `flow-synthesize_documents-0a1cdd73/summarize_1`
- Speed: prefill 1,241 tokens/s (0.5 s), generation 77.9 tokens/s (1.5 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)

Nothing on the focus.

## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

## Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

## Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.
```

Result:

```text
## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

## Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

## Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.
```

### 23. `summarize[1].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "document": "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "overview": "## In short\nThe provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.\n\n## Key points\n* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].\n\n## Open questions or gaps\nThe document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.",
  "with_parts": false,
  "parts": "## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 7. Step 5: Standard Markdown & Metadata Rendering Engine (11 sections)\n\nNothing on the focus.\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > 8. End-to-End Pipeline Integration Code … Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts > Deploy Swiftalk AI Developer Community & Knowledge Infrastructure (5 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md

## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

## Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

## Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.
```

### 24. `summarize[2].one` · flow · completed · 6.2 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "file": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Function Calling - Mistral documentation.md

## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

## Open questions or gaps
The document does not address any part of the focus.
```

### 25. `summarize[2].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:12 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Function Calling - Mistral documentation.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Function Calling - Mistral documentation.md", "total_chunks": 23, "sections": [ { "header": "Function Calling \| Mistral documentation", "first_chunk": 898, "last_chunk": 898, "chunk_count": 1 }, { "header": "Function Calling", "first_chunk": 899, "last_chunk": 899, "chunk_count": 1 }, { "header": "Function Calling > Before You Start > Available Models", "first_chunk": 900, "last_chunk": 900, "chunk_count": 1 }, { "head… |

Result:

```json
{
  "file_path": "local-prompts/Function Calling - Mistral documentation.md",
  "total_chunks": 23,
  "sections": [
    {
      "header": "Function Calling | Mistral documentation",
      "first_chunk": 898,
      "last_chunk": 898,
      "chunk_count": 1
    },
    {
      "header": "Function Calling",
      "first_chunk": 899,
      "last_chunk": 899,
      "chunk_count": 1
    },
    {
      "header": "Function Calling > Before You Start > Available Models",
      "first_chunk": 900,
      "last_chunk": 900,
      "chunk_count": 1
    },
    {
      "header": "Function Calling > Five Steps",
      "first_chunk": 901,
      "last_chunk": 902,
      "chunk_count": 2
    },
    {
      "header": "Function Calling > Five Steps > Functions and System Definitions",
      "first_chunk": 903,
      "last_chunk": 906,
      "chunk_count": 4
    },
    {
      "header": "Function Calling > Five Steps > Query the Model",
      "first_chunk": 907,
      "last_chunk": 907,
      "chunk_count": 1
    },
    {
      "header": "Function Calling > Five Steps > Generate Function Arguments",
      "first_chunk": 908,
      "last_chunk": 911,
      "chunk_count": 4
    },
    {
      "header": "Function Calling > Five Steps > Execute Functions",
      "first_chunk": 912,
      "last_chunk": 913,
      "chunk_count": 2
    },
    {
      "header": "Function Calling > Five Steps > Generate Followup Answer",
      "first_chunk": 914,
      "last_chunk": 914,
      "chunk_count": 1
    },
    {
      "header": "Function Calling > Full Example",
      "first_chunk": 915,
      "last_chunk": 919,
      "chunk_count": 5
    },
    {
      "header": "Function Calling > More",
      "first_chunk": 920,
      "last_chunk": 920,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)",
      "headers": [
        "Function Calling | Mistral documentation",
        "Function Calling",
        "Function Calling > Before You Start > Available Models",
        "Function Calling > Five Steps",
        "Function Calling > Five Steps > Functions and System Definitions",
        "Function Calling > Five Steps > Query the Model",
        "Function Calling > Five Steps > Generate Function Arguments",
        "Function Calling > Five Steps > Execute Functions",
        "Function Calling > Five Steps > Generate Followup Answer"
      ],
      "first_chunk": 898,
      "last_chunk": 914,
      "chunk_count": 17
    },
    {
      "title": "Function Calling > Full Example & Function Calling > More",
      "headers": [
        "Function Calling > Full Example",
        "Function Calling > More"
      ],
      "first_chunk": 915,
      "last_chunk": 920,
      "chunk_count": 6
    }
  ]
}
```

### 26. `summarize[2].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "windows": [
    {
      "title": "Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)",
      "headers": [
        "Function Calling | Mistral documentation",
        "Function Calling",
        "Function Calling > Before You Start > Available Models",
        "Function Calling > Five Steps",
        "Function Calling > Five Steps > Functions and System Definitions",
        "Function Calling > Five Steps > Query the Model",
        "Function Calling > Five Steps > Generate Function Arguments",
        "Function Calling > Five Steps > Execute Functions",
        "Function Calling > Five Steps > Generate Followup Answer"
      ],
      "first_chunk": 898,
      "last_chunk": 914,
      "chunk_count": 17
    },
    {
      "title": "Function Calling > Full Example & Function Calling > More",
      "headers": [
        "Function Calling > Full Example",
        "Function Calling > More"
      ],
      "first_chunk": 915,
      "last_chunk": 920,
      "chunk_count": 6
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)",
    "headers": [
      "Function Calling | Mistral documentation",
      "Function Calling",
      "Function Calling > Before You Start > Available Models",
      "Function Calling > Five Steps",
      "Function Calling > Five Steps > Functions and System Definitions",
      "Function Calling > Five Steps > Query the Model",
      "Function Calling > Five Steps > Generate Function Arguments",
      "Function Calling > Five Steps > Execute Functions",
      "Function Calling > Five Steps > Generate Followup Answer"
    ],
    "first_chunk": 898,
    "last_chunk": 914,
    "chunk_count": 17
  },
  {
    "title": "Function Calling > Full Example & Function Calling > More",
    "headers": [
      "Function Calling > Full Example",
      "Function Calling > More"
    ],
    "first_chunk": 915,
    "last_chunk": 920,
    "chunk_count": 6
  }
]
```

### 27. `summarize[2].one.parts` · loop · completed · 4.4 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:17

### 28. `summarize[2].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:12

Inputs:

```json
{
  "first_chunk": 898,
  "last_chunk": 914
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:12 | `knowledge_fetch_chunks` | {"first_chunk": 898, "last_chunk": 914} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function Calling - Mistral documentation.md: chunks 898-914 (17) === ## Function Calling \| Mistral documentation # Function Calling \| Mistral documentation Source: https://docs.mistral.ai/inference/conversations/function-calling, retrieved 2026-12-27 - Models and inference - Conversations - Function Calling ## Function Calling # Function Calling Function calling, under the Tool Calling umbrella, allows Mistral models to connect t… |

Result:

```text
=== local-prompts/Function Calling - Mistral documentation.md: chunks 898-914 (17) ===


## Function Calling | Mistral documentation

# Function Calling | Mistral documentation

Source: https://docs.mistral.ai/inference/conversations/function-calling, retrieved 2026-12-27

- Models and inference
- Conversations
- Function Calling


## Function Calling

# Function Calling

Function calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.

Before continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.


## Function Calling > Before You Start > Available Models

### Available Models

Currently, among the function calling capable models, we have the following non-exhaustive list:

| General Models | Specialized Models | Reasoning Models | 
|---|---|---|
| Mistral Large 4 - mistral-large-latest | Devstral 2.0 - devstral-latest | Magistral Medium 1.2 - magistral-medium-latest | 
| Mistral Medium 3.5 - mistral-medium-latest | Devstral Small 2 - devstral-small-latest | Magistral Small 1.2 - magistral-small-latest | 
| Mistral Small 4 - mistral-small-latest | Voxtral Small - voxtral-small-latest | |
| Mistral Small Creative - labs-mistral-small-creative | Codestral - codestral-latest | |
| Ministral 3 14B - ministral-14b-latest | ||
| Ministral 3 8B - ministral-8b-latest | ||
| Ministral 3 3B - ministral-3b-latest |

For more exhaustive information about all our models, visit the Models Page.


## Function Calling > Five Steps

## Five Steps

At a glance, there are five main steps with function calling:

- **1. Developer:**Specify Functions/Tools, and a System Prompt (optional)
- **2. User:**Query the Model powered with the new Functions/Tools
- **3. Model:**Generates function arguments if applicable when necessary
- **4. Developer:**Executes the corresponding function to obtain tool results
- **5. Model:**Generates an answer based on the tool results

In general, a chat with function calling will always look like the following:

| Sequence Type | Role Flow | 
|---|---|
| No Function Call | system* →user→assistant→user→ ... | 
| Function Calling | system* →user→assistantfunction call 1 →toolresult 1 →assistant→ user → ... | 
| Successive Function Calling | system* →user→assistantfc.1 →toolr.1 →assistantfc.2 →toolr.2→assistant→user→ ... | 
| Parallel Function Calling | system* →user→assistantfc.1, fc.2 →toolr.1 →toolr.2 →assistant→user→ ... | 
| *optional |

In this guide, we will walk through a **simple function calling example** to demonstrate how function calling works with Mist
… (9,998 more characters)
```

### 29. `summarize[2].one.parts[0].summary` · agent · completed · 2.8 s

- Started 2026-12-28 23:40:12, ended 2026-12-28 23:40:15

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "section": "Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function Calling - Mistral documentation.md: chunks 898-914 (17) ===\n\n\n## Function Calling | Mistral documentation\n\n# Function Calling | Mistral documentation\n\nSource: https://docs.mistral.ai/inference/conversations/function-calling, retrieved 2026-12-27\n\n- Models and inference\n- Conversations\n- Function Calling\n\n\n## Function Calling\n\n# Function Calling\n\nFunction calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.\n\nBefore continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.\n\n\n## Function Calling > Before You Start > Available Models\n\n### Available Models\n\nCurrently, among the function calling capable models, we have the following non-exhaustive list:\n\n| General Models | Specialized Models | Reasoning Models | \n|---|---|---|\n| Mistral Large 4 - mistral-large-latest | Devstral 2.0 - devstral-latest | Magistral Medium 1.2 - magistral-medium-latest | \n| Mistral Medium 3.5 - mistral-medium-latest | Devstral Small 2 - devstral-small-latest | Magistral Small 1.2 - magistral-small-latest | \n| Mistral Small 4 - mistral-small-latest | Voxtral Small - voxtral-small-latest | |\n| Mistral Small Creative - labs-mistral-small-creative | Codestral - codestral-latest | |\n| Ministral 3 14B - ministral-14b-latest | ||\n| Ministral 3 8B - ministral-8b-latest | ||\n| Ministral 3 3B - ministral-3b-latest |\n\nFor more exhaustive information about all our models, visit the Models Page.\n\n\n## Function Calling > Five Steps\n\n## Five Steps\n\nAt a glance, there are five main steps with function calling:\n\n- **1. Developer:**Specify Functions/Tools, and a System Prompt (optional)\n- **2. User:**Query the Model powered with the new Functions/Tools\n- **3. Model:**Generates function arguments if applicable when necessary\n- **4. Developer:**Executes the corresponding function to obtain tool results\n- **5. Model:**Generates an answer based on the tool results\n\nIn general, a chat with function calling will always look like the following:\n\n| Sequence Type | Role Flow | \n|---|---|\n| No Function Call | system* →user→assistant→user→ ... | \n| Function Calling | system* →user→assistantfunction call 
… (10,903 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,783 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_2/parts_0`
- Speed: prefill 1,447 tokens/s (2.6 s), generation 77.7 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function Calling - Mistral documentation.md** (Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function Calling - Mistral documentation.md: chunks 898-914 (17) ===


## Function Calling | Mistral documentation

# Function Calling | Mistral documentation

Source: https://docs.mistral.ai/inference/conversations/function-calling, retrieved 2026-12-27

- Models and inference
- Conversations
- Function Calling


## Function Calling

# Function Calling

Function calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.

Before continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.


## Function Calling > Before You Start > Available Models

### Available Models

Currently, among the function calling capable models, we have the following non-exhaustive list:

| General Models | Specialized Models | Reasoning Models | 
|---|---|---|
| Mistral Large 4 - mistral-large-latest | Devstral 2.0 - devstral-latest | Magistral Medium 1.2 - magistral-medium-latest | 
| Mistral Medium 3.5 - mistral-medium-latest | Devstral Small 2 - devstral-small-latest | Magistral Small 1.2 - magistral-small-latest | 
| Mistral Small 4 - mistral-small-latest | Voxtral Small - voxtral-small-latest | |
| Mistral Small Creative - labs-mistral-small-creative | Codestral - codestral-latest | |
| Ministral 3 14B - ministral-14b-latest | ||
| Ministral 3 8B - ministral-8b-latest | ||
| Ministral 3 3B - ministral-3b-latest |

For more exhaustive information about all our models, visit the Models Page.


## Function Calling > Five Steps

## Five Steps

At a glance, there are five main steps with function calling:

- **1. Developer:**Specify Functions/Tools, and a System Prompt (optional)
- **2. User:**Query the Model powered with the new Functions/Tools
- **3. Model:**Generates function arguments if applicable when necessary
- **4. Developer:**Executes the corresponding function to obtain tool results
- **5. Model:**Generates an answer based on the tool results

In general, a chat with function calling will always look like the following:

| Sequence Type | Role Flow | 
|---|---|
| No Function Call | system* →user→assistant→user→ ... | 
| Function Calling | system* →user→assistantfunction call 1 →toolresult 1 →assistant→ user → ... | 
| Successive Function Calling | system* →user→assistantfc.1 →toolr.1 →assistantfc.2 →toolr.2→assistant→user→ ... | 
| Parallel Function Calling | system* →user→assistantfc.1, fc.2 →toolr.1 →toolr.2 →assistant→user→ ... | 
| *optional |

In this guide, we will walk through a **simple function calling example** to demonstrate how function calling works with Mistral models in these five steps.

Before we get started, let's assume we have a dataframe consisting of payment transactions. When users ask questions about this dataframe, they can use certain tools to answer questions about this data. This is just an example to emulate an external database that the LLM cannot directly access.

import pandas as pd
# Assuming we have the following data
data = {
    'transaction_id': ['T1001', 'T1002', 'T1003', 'T1004', 'T1005'],
    'customer_id': ['C001', 'C002', 'C003', 'C002', 'C001'],
    'payment_amount': [125.50, 89.99, 120.00, 54.30, 210.20],
    'payment_date': ['2021-10-05', '2021-10-06', '2021-10-07', '2021-10-05', '2021-10-08'],
    'payment_status': ['Paid', 'Unpaid', 'Paid', 'Paid', 'Pending']
}
# Create DataFrame
df = pd.DataFrame(data)



## Function Calling > Five Steps > Functions and System Definitions

### Functions and System Definitions

Developers can define all the necessary tools for their use cases. Often, we might have multiple tools at our disposal. For this example, let's consider we have two functions as our two tools:

- retrieve_payment_status: To retrieve payment status given a transaction ID.
- retrieve_payment_date: To retrieve payment date given a transaction ID.

def retrieve_payment_status(transaction_id: str) -> str:
    "Get payment status of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'status': df[df.transaction_id == transaction_id].payment_status.item()})
    return json.dumps({'error': 'transaction id not found.'})
def retrieve_payment_date(transaction_id: str) -> str:
    "Get payment date of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'date': df[df.transaction_id == transaction_id].payment_date.item()})
    return json.dumps({'error': 'transaction id not found.'})


For ease of use, we will organize the two functions into a dictionary where keys represent the function names, and values are the functions themselves.
**This allows us to dynamically cal
… (7,957 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 30. `summarize[2].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:15, ended 2026-12-28 23:40:15

Inputs:

```json
{
  "first_chunk": 915,
  "last_chunk": 920
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:15 | `knowledge_fetch_chunks` | {"first_chunk": 915, "last_chunk": 920} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function Calling - Mistral documentation.md: chunks 915-920 (6) === ## Function Calling > Full Example ## Full Example Below you can find a full example of the above steps looping to simulate a chat session, interactively handling successive and/or parallel tool calls. # Imports import pandas as pd import os from mistralai import Mistral import json # Example Dataset to query from data = { 'transaction_id': ['T1001', 'T1002', 'T100… |

Result:

```text
=== local-prompts/Function Calling - Mistral documentation.md: chunks 915-920 (6) ===


## Function Calling > Full Example

## Full Example

Below you can find a full example of the above steps looping to simulate a chat session, interactively handling successive and/or parallel tool calls.

# Imports
import pandas as pd
import os
from mistralai import Mistral
import json
# Example Dataset to query from
data = {
    'transaction_id': ['T1001', 'T1002', 'T1003', 'T1004', 'T1005'],
    'customer_id': ['C001', 'C002', 'C003', 'C002', 'C001'],
    'payment_amount': [125.50, 89.99, 120.00, 54.30, 210.20],
    'payment_date': ['2021-10-05', '2021-10-06', '2021-10-07', '2021-10-05', '2021-10-08'],
    'payment_status': ['Paid', 'Unpaid', 'Paid', 'Paid', 'Pending']
}
df = pd.DataFrame(data)
# Functions to be used as tools
def retrieve_payment_status(transaction_id: str) -> str:
    "Get payment status of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'status': df[df.transaction_id == transaction_id].payment_status.item()})
    return json.dumps({'error': 'transaction id not found.'})
def retrieve_payment_date(transaction_id: str) -> str:
    "Get payment date of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'date': df[df.transaction_id == transaction_id].payment_date.item()})
    return json.dumps({'error': 'transaction id not found.'})
# Map function names to the functions
names_to_functions = {
    'retrieve_payment_status': retrieve_payment_status,
    'retrieve_payment_date': retrieve_payment_date,
}
# Define the system prompt

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. You can use the following tools to help answer the user's questions related to payment transactions."
    }
]
# Define the tools specifications
tools = [
    {
        "type": "function",
        "function": {
            "name": "retrieve_payment_status",
            "description": "Get payment status of a transaction",
            "parameters": {
                "type": "object",
                "properties": {
                    "transaction_id": {
                        "type": "string",
                        "description": "The transaction id.",
                    }
                },
                "required": ["transaction_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "retrieve_payment_date",
            "description": "Get payment date of a transaction",
            "parameters": {
                "type": "object",
                "properties": {
                    "transaction_id": {
                        "type": "string",
                        "description": "The transaction id.",
                    }
                },
                "required": ["transaction_id"],
            },
        },
    }
]

# Note: You can specify multiple parameters for each 
… (2,663 more characters)
```

### 31. `summarize[2].one.parts[1].summary` · agent · completed · 1.6 s

- Started 2026-12-28 23:40:15, ended 2026-12-28 23:40:17

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "section": "Function Calling > Full Example & Function Calling > More",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function Calling - Mistral documentation.md: chunks 915-920 (6) ===\n\n\n## Function Calling > Full Example\n\n## Full Example\n\nBelow you can find a full example of the above steps looping to simulate a chat session, interactively handling successive and/or parallel tool calls.\n\n# Imports\nimport pandas as pd\nimport os\nfrom mistralai import Mistral\nimport json\n# Example Dataset to query from\ndata = {\n    'transaction_id': ['T1001', 'T1002', 'T1003', 'T1004', 'T1005'],\n    'customer_id': ['C001', 'C002', 'C003', 'C002', 'C001'],\n    'payment_amount': [125.50, 89.99, 120.00, 54.30, 210.20],\n    'payment_date': ['2021-10-05', '2021-10-06', '2021-10-07', '2021-10-05', '2021-10-08'],\n    'payment_status': ['Paid', 'Unpaid', 'Paid', 'Paid', 'Pending']\n}\ndf = pd.DataFrame(data)\n# Functions to be used as tools\ndef retrieve_payment_status(transaction_id: str) -> str:\n    \"Get payment status of a transaction\"\n    if transaction_id in df.transaction_id.values:\n        return json.dumps({'status': df[df.transaction_id == transaction_id].payment_status.item()})\n    return json.dumps({'error': 'transaction id not found.'})\ndef retrieve_payment_date(transaction_id: str) -> str:\n    \"Get payment date of a transaction\"\n    if transaction_id in df.transaction_id.values:\n        return json.dumps({'date': df[df.transaction_id == transaction_id].payment_date.item()})\n    return json.dumps({'error': 'transaction id not found.'})\n# Map function names to the functions\nnames_to_functions = {\n    'retrieve_payment_status': retrieve_payment_status,\n    'retrieve_payment_date': retrieve_payment_date,\n}\n# Define the system prompt\n\nmessages = [\n    {\n        \"role\": \"system\",\n        \"content\": \"You are a helpful assistant. You can use the following tools to help answer the user's questions related to payment transactions.\"\n    }\n]\n# Define the tools specifications\ntools = [\n    {\n        \"type\": \"function\",\n        \"function\": {\n            \"name\": \"retrieve_payment_status\",\n            \"description\": \"Get payment status of a transaction\",\n            \"parameters\": {\n                \"type\": \"object\",\n                \"properties\": {\n                    \"transaction_id\": {\n                        \"type\": \"string\",\n                        \"description\": \"The transaction id.\",\n                    }\n                },\n                \"required\": [\"transaction_id\"],\n            },\n        },\n    },\n    {\n        \"type\": \"function\",\n        \"function\": {\n            \"name\": \"retrieve_payment_date\",\n            \"description\": \"Get payment date of a transact
… (3,218 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,966 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_2/parts_1`
- Speed: prefill 1,391 tokens/s (1.4 s), generation 78.9 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function Calling - Mistral documentation.md** (Function Calling > Full Example & Function Calling > More), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function Calling - Mistral documentation.md: chunks 915-920 (6) ===


## Function Calling > Full Example

## Full Example

Below you can find a full example of the above steps looping to simulate a chat session, interactively handling successive and/or parallel tool calls.

# Imports
import pandas as pd
import os
from mistralai import Mistral
import json
# Example Dataset to query from
data = {
    'transaction_id': ['T1001', 'T1002', 'T1003', 'T1004', 'T1005'],
    'customer_id': ['C001', 'C002', 'C003', 'C002', 'C001'],
    'payment_amount': [125.50, 89.99, 120.00, 54.30, 210.20],
    'payment_date': ['2021-10-05', '2021-10-06', '2021-10-07', '2021-10-05', '2021-10-08'],
    'payment_status': ['Paid', 'Unpaid', 'Paid', 'Paid', 'Pending']
}
df = pd.DataFrame(data)
# Functions to be used as tools
def retrieve_payment_status(transaction_id: str) -> str:
    "Get payment status of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'status': df[df.transaction_id == transaction_id].payment_status.item()})
    return json.dumps({'error': 'transaction id not found.'})
def retrieve_payment_date(transaction_id: str) -> str:
    "Get payment date of a transaction"
    if transaction_id in df.transaction_id.values:
        return json.dumps({'date': df[df.transaction_id == transaction_id].payment_date.item()})
    return json.dumps({'error': 'transaction id not found.'})
# Map function names to the functions
names_to_functions = {
    'retrieve_payment_status': retrieve_payment_status,
    'retrieve_payment_date': retrieve_payment_date,
}
# Define the system prompt

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. You can use the following tools to help answer the user's questions related to payment transactions."
    }
]
# Define the tools specifications
tools = [
    {
        "type": "function",
        "function": {
            "name": "retrieve_payment_status",
            "description": "Get payment status of a transaction",
            "parameters": {
                "type": "object",
                "properties": {
                    "transaction_id": {
                        "type": "string",
                        "description": "The transaction id.",
                    }
                },
                "required": ["transaction_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "retrieve_payment_date",
            "description": "Get payment date of a transaction",
            "parameters": {
                "type": "object",
                "properties": {
                    "transaction_id": {
                        "type": "string",
                        "description": "The transaction id.",
                    }
                },
                "required": ["transaction_id"],
            },
        },
    }
]

# Note: You can specify multiple parameters for each function in the `properties` object.
# Initialize the client and model
api_key = os.environ["MISTRAL_API_KEY"]
model = "mistral-large-latest"
client = Mistral(api_key=api_key)
temperature = 0.1
top_p = 0.9
# Chat loop
while True:
    # The user query, example: "What's the status of my transaction T1001? After receiving the answer, provide the current status of T1001. After that, look for the next one between T1002 if previous status was 'Paid' and T1003 if previous status was 'Unpaid'."
    user_query = input("User: ")
    if not user_query:
        break
    messages.append({"role": "user", "content": user_query})
    # Call the model
    response = client.chat.complete(
        model = model,
        messages = messages,
        tools = tools,
        temperature = temperature,
        top_p = top_p
    )
    # Add the response message to the messages list
    messages.append(response.choices[0].message)
    # Retrieve the function name and arguments if any, interactively until the model returns a final answer
    while response.choices[0].message.tool_calls:
        # Print content in case we have interleaved tool calls and text content
        if response.choices[0].message.content:
            print("Assistant:", response.choices[0].message.content)

        # Handle each tool call
        for tool_call in response.choices[0].message.tool_calls:
            function_name = tool_call.function.name # The function name to call
            function_params = json.loads(tool_call.function.arguments) # The function arguments
            function_result = names_to_functionsfunction_name # The function result
            # Print the function call
            print(f"Tool {tool_call.id}:", f"{function_name}({function_params}) -> {function_result}")
            # Add the function result to the messages list and call model
            messages.append({
                "role":"tool",
                "name":function_name,
                "content":function_result,
                "tool_call_id":tool_call.id
            })
        response = client.chat.complete(
            model = mod
… (567 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 32. `summarize[2].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:17, ended 2026-12-28 23:40:17

Inputs:

```json
{
  "windows": [
    {
      "title": "Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)",
      "headers": [
        "Function Calling | Mistral documentation",
        "Function Calling",
        "Function Calling > Before You Start > Available Models",
        "Function Calling > Five Steps",
        "Function Calling > Five Steps > Functions and System Definitions",
        "Function Calling > Five Steps > Query the Model",
        "Function Calling > Five Steps > Generate Function Arguments",
        "Function Calling > Five Steps > Execute Functions",
        "Function Calling > Five Steps > Generate Followup Answer"
      ],
      "first_chunk": 898,
      "last_chunk": 914,
      "chunk_count": 17
    },
    {
      "title": "Function Calling > Full Example & Function Calling > More",
      "headers": [
        "Function Calling > Full Example",
        "Function Calling > More"
      ],
      "first_chunk": 915,
      "last_chunk": 920,
      "chunk_count": 6
    }
  ],
  "summaries": [
    "Nothing on the focus.",
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)

Nothing on the focus.

## Function Calling > Full Example & Function Calling > More

Nothing on the focus.
```

### 33. `summarize[2].one.overview` · agent · completed · 1.6 s

- Started 2026-12-28 23:40:17, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)\n\nNothing on the focus.\n\n## Function Calling > Full Example & Function Calling > More\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 527 tokens in, 104 out, session `flow-synthesize_documents-0a1cdd73/summarize_2`
- Speed: prefill 1,603 tokens/s (0.3 s), generation 84.6 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Function Calling - Mistral documentation.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)

Nothing on the focus.

## Function Calling > Full Example & Function Calling > More

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

## Open questions or gaps
The document does not address any part of the focus.
```

Result:

```text
## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

## Open questions or gaps
The document does not address any part of the focus.
```

### 34. `summarize[2].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function Calling - Mistral documentation.md",
  "overview": "## In short\nThe document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]\n* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]\n\n## Open questions or gaps\nThe document does not address any part of the focus.",
  "with_parts": false,
  "parts": "## Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)\n\nNothing on the focus.\n\n## Function Calling > Full Example & Function Calling > More\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Function Calling - Mistral documentation.md

## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

## Open questions or gaps
The document does not address any part of the focus.
```

### 35. `summarize[3].one` · flow · completed · 10.2 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "file": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md

## In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

## Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellent starting points in 2026" [In short].
- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].

## Open questions or gaps
- The document does not explain why small models specifically suffer from "polluted" JSON or hallucinated functions.
- There is no information provided regarding the performance or characteristics of Gemma.
```

### 36. `summarize[3].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:18 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Function calling and structured JSON outputs with Ollama.md", "total_chunks": 12, "sections": [ { "header": "Function calling and structured JSON outputs with Ollama", "first_chunk": 921, "last_chunk": 921, "chunk_count": 1 }, { "header": "Function calling and structured JSON outputs with Ollama > #Why function calling locally", "first_chunk": 922, "last_chunk": 923, "chunk_count": 2 }, { "header": "Function calling and… |

Result:

```json
{
  "file_path": "local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "total_chunks": 12,
  "sections": [
    {
      "header": "Function calling and structured JSON outputs with Ollama",
      "first_chunk": 921,
      "last_chunk": 921,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Why function calling locally",
      "first_chunk": 922,
      "last_chunk": 923,
      "chunk_count": 2
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Requirements and compatible models",
      "first_chunk": 924,
      "last_chunk": 924,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter",
      "first_chunk": 925,
      "last_chunk": 925,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)",
      "first_chunk": 926,
      "last_chunk": 926,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python",
      "first_chunk": 927,
      "last_chunk": 927,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #The call → execution → response loop",
      "first_chunk": 928,
      "last_chunk": 928,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Schema validation and retry patterns",
      "first_chunk": 929,
      "last_chunk": 929,
      "chunk_count": 1
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #The pitfalls of small models in tool use",
      "first_chunk": 930,
      "last_chunk": 931,
      "chunk_count": 2
    },
    {
      "header": "Function calling and structured JSON outputs with Ollama > #Go further",
      "first_chunk": 932,
      "last_chunk": 932,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)",
      "headers": [
        "Function calling and structured JSON outputs with Ollama",
        "Function calling and structured JSON outputs with Ollama > #Why function calling locally",
        "Function calling and structured JSON outputs with Ollama > #Requirements and compatible models",
        "Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter",
        "Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)",
        "Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python",
        "Function calling and structured JSON outputs with Ollama > 
… (436 more characters)
```

### 37. `summarize[3].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)",
      "headers": [
        "Function calling and structured JSON outputs with Ollama",
        "Function calling and structured JSON outputs with Ollama > #Why function calling locally",
        "Function calling and structured JSON outputs with Ollama > #Requirements and compatible models",
        "Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter",
        "Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)",
        "Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python",
        "Function calling and structured JSON outputs with Ollama > #The call → execution → response loop",
        "Function calling and structured JSON outputs with Ollama > #Schema validation and retry patterns",
        "Function calling and structured JSON outputs with Ollama > #The pitfalls of small models in tool use",
        "Function calling and structured JSON outputs with Ollama > #Go further"
      ],
      "first_chunk": 921,
      "last_chunk": 932,
      "chunk_count": 12
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)",
    "headers": [
      "Function calling and structured JSON outputs with Ollama",
      "Function calling and structured JSON outputs with Ollama > #Why function calling locally",
      "Function calling and structured JSON outputs with Ollama > #Requirements and compatible models",
      "Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter",
      "Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)",
      "Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python",
      "Function calling and structured JSON outputs with Ollama > #The call → execution → response loop",
      "Function calling and structured JSON outputs with Ollama > #Schema validation and retry patterns",
      "Function calling and structured JSON outputs with Ollama > #The pitfalls of small models in tool use",
      "Function calling and structured JSON outputs with Ollama > #Go further"
    ],
    "first_chunk": 921,
    "last_chunk": 932,
    "chunk_count": 12
  }
]
```

### 38. `summarize[3].one.parts` · loop · completed · 4.7 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:23

### 39. `summarize[3].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:18

Inputs:

```json
{
  "first_chunk": 921,
  "last_chunk": 932
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:18 | `knowledge_fetch_chunks` | {"first_chunk": 921, "last_chunk": 932} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function calling and structured JSON outputs with Ollama.md: chunks 921-932 (12) === ## Function calling and structured JSON outputs with Ollama # Function calling and structured JSON outputs with Ollama Source: https://bestllmfor.com/guide/ollama-function-calling-sorties-json/, retrieved 2026-12-27 Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — … |

Result:

```text
=== local-prompts/Function calling and structured JSON outputs with Ollama.md: chunks 921-932 (12) ===


## Function calling and structured JSON outputs with Ollama

# Function calling and structured JSON outputs with Ollama

Source: https://bestllmfor.com/guide/ollama-function-calling-sorties-json/, retrieved 2026-12-27

Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.


## Function calling and structured JSON outputs with Ollama > #Why function calling locally

## #Why function calling locally

An LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.

Locally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.

- Guaranteed JSON output
- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.
- Function calling
- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.
- 100% local
- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.


## Function calling and structured JSON outputs with Ollama > #Requirements and compatible models

## #Requirements and compatible models

Benefit from our experience and a guided path to build your local copilot and get comfortable with your coding assistant.

- Lifetime online access
- PDF + files
- Refunded within 30 days

JSON mode (the format parameter) works with any model. Function calling via tools, however, requires a model trained for tool use—otherwise the tool_calls field remains empty. Models aren't all equal: a “compatible” 3B often gets arguments wrong, while a 14B+ holds up on simple schemas.

- Ollama installed
- Daemon started and reachable at http://localhost:11434. Verify with ollama list.
- Python SDK
- pip install ollama pydantic — le client officiel plus Pydantic pour la validation.

… (6,109 more characters)
```

### 40. `summarize[3].one.parts[0].summary` · agent · completed · 4.7 s

- Started 2026-12-28 23:40:18, ended 2026-12-28 23:40:23

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "section": "Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function calling and structured JSON outputs with Ollama.md: chunks 921-932 (12) ===\n\n\n## Function calling and structured JSON outputs with Ollama\n\n# Function calling and structured JSON outputs with Ollama\n\nSource: https://bestllmfor.com/guide/ollama-function-calling-sorties-json/, retrieved 2026-12-27\n\nFunction calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.\n\n\n## Function calling and structured JSON outputs with Ollama > #Why function calling locally\n\n## #Why function calling locally\n\nAn LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.\n\nLocally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.\n\n- Guaranteed JSON output\n- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.\n- Function calling\n- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.\n- 100% local\n- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.\n\n\n## Function calling and structured JSON outputs with Ollama > #Requirements and compatible models\n\n## #Requirements and compatible models\n\nBenefit from our experience and a guided path to build your local copilot and get comfortable with your coding assistant.\n\n- Lifetime online access\n- PDF + files\n- Refunded within 30 days\n\nJSON mode (the format parameter) works with any model. Func
… (6,636 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,520 tokens in, 205 out, session `flow-synthesize_documents-0a1cdd73/summarize_3/parts_0`
- Speed: prefill 1,407 tokens/s (1.8 s), generation 73.5 tokens/s (2.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md** (Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function calling and structured JSON outputs with Ollama.md: chunks 921-932 (12) ===


## Function calling and structured JSON outputs with Ollama

# Function calling and structured JSON outputs with Ollama

Source: https://bestllmfor.com/guide/ollama-function-calling-sorties-json/, retrieved 2026-12-27

Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.


## Function calling and structured JSON outputs with Ollama > #Why function calling locally

## #Why function calling locally

An LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.

Locally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.

- Guaranteed JSON output
- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.
- Function calling
- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.
- 100% local
- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.


## Function calling and structured JSON outputs with Ollama > #Requirements and compatible models

## #Requirements and compatible models

Benefit from our experience and a guided path to build your local copilot and get comfortable with your coding assistant.

- Lifetime online access
- PDF + files
- Refunded within 30 days

JSON mode (the format parameter) works with any model. Function calling via tools, however, requires a model trained for tool use—otherwise the tool_calls field remains empty. Models aren't all equal: a “compatible” 3B often gets arguments wrong, while a 14B+ holds up on simple schemas.

- Ollama installed
- Daemon started and reachable at http://localhost:11434. Verify with ollama list.
- Python SDK
- pip install ollama pydantic — le client officiel plus Pydantic pour la validation.
- Reliable tool-use model
- qwen3.5:9b, mistral-small (24B), and gpt-oss:20b are excellent starting points in 2026. In Q4: Qwen 3.5 9B ≈ 6.6 GB, a 24B ≈ 14 GB of VRAM.
- Recommended GPU
- An RTX 3060 12GB runs Qwen 3.5 9B comfortably; target a 20–24B model (RTX 4070/4080 16 GB) for truly reliable tool use.


## Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter

## #Force valid JSON with the format parameter

The simplest case: you want the model to always respond with JSON, never free-form text. Pass format: 'json' to the chat call. Ollama then constrains decoding token by token to produce a syntactically valid object. Important: keep an explicit instruction in the prompt describing the expected fields; otherwise, the model will invent a structure.


## Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)

## #Schema-based structured JSON (structured outputs)

Since late 2024, Ollama has also accepted a complete JSON schema in format (not just the string 'json'). Decoding is then constrained to follow the schema: types, required fields, and enumerations. This is much more robust than 'json' alone, because the model structurally cannot produce a nonconforming object. With Pydantic, you can generate the schema automatically.

Here, decoding is locked to the Person schema, and model_validate_json runs another validation pass on the Python side. Double safety net: the output is guaranteed to be parseable AND conform to the declared types. This is the recommended pattern for any data extraction in local production.


## Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python

## #The tools API step by step in Python

Let's move on to real function calling. Declare the functions in the tools field using the OpenAI format (name, description, parameters in JSON Schema). The model reads these definitions and, if it decides calling a func
… (4,115 more characters)
```

Answer:

```text
- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.
- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.
- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON.
- For reliable tool use, the text recommends using models with 14B+ parameters.
- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026."
- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise.
```

Result:

```text
- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.
- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.
- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON.
- For reliable tool use, the text recommends using models with 14B+ parameters.
- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026."
- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise.
```

### 41. `summarize[3].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:23, ended 2026-12-28 23:40:23

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)",
      "headers": [
        "Function calling and structured JSON outputs with Ollama",
        "Function calling and structured JSON outputs with Ollama > #Why function calling locally",
        "Function calling and structured JSON outputs with Ollama > #Requirements and compatible models",
        "Function calling and structured JSON outputs with Ollama > #Force valid JSON with the format parameter",
        "Function calling and structured JSON outputs with Ollama > #Schema-based structured JSON (structured outputs)",
        "Function calling and structured JSON outputs with Ollama > #The tools API step by step in Python",
        "Function calling and structured JSON outputs with Ollama > #The call → execution → response loop",
        "Function calling and structured JSON outputs with Ollama > #Schema validation and retry patterns",
        "Function calling and structured JSON outputs with Ollama > #The pitfalls of small models in tool use",
        "Function calling and structured JSON outputs with Ollama > #Go further"
      ],
      "first_chunk": 921,
      "last_chunk": 932,
      "chunk_count": 12
    }
  ],
  "summaries": [
    "- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.\n- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.\n- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or \"polluted\" JSON.\n- For reliable tool use, the text recommends using models with 14B+ parameters.\n- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as \"excellent starting points in 2026.\"\n- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise."
  ]
}
```

Result:

```text
## Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)

- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.
- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.
- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON.
- For reliable tool use, the text recommends using models with 14B+ parameters.
- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026."
- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise.
```

### 42. `summarize[3].one.overview` · agent · completed · 5.3 s

- Started 2026-12-28 23:40:23, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)\n\n- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.\n- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.\n- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or \"polluted\" JSON.\n- For reliable tool use, the text recommends using models with 14B+ parameters.\n- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as \"excellent starting points in 2026.\"\n- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 718 tokens in, 401 out, session `flow-synthesize_documents-0a1cdd73/summarize_3`
- Speed: prefill 1,427 tokens/s (0.5 s), generation 84.6 tokens/s (4.7 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)

- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.
- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.
- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON.
- For reliable tool use, the text recommends using models with 14B+ parameters.
- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026."
- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise.
</external_data>
```

Answer:

```text
## In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

## Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellent starting points in 2026" [In short].
- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].

## Open questions or gaps
- The document does not explain why small models specifically suffer from "polluted" JSON or hallucinated functions.
- There is no information provided regarding the performance or characteristics of Gemma.
```

Result:

```text
## In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

## Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellent starting points in 2026" [In short].
- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].

## Open questions or gaps
- The document does not explain why small models specifically suffer from "polluted" JSON or hallucinated functions.
- There is no information provided regarding the performance or characteristics of Gemma.
```

### 43. `summarize[3].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "overview": "## In short\nThe document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as \"excellent starting points in 2026,\" and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.\n\n## Key points\n- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].\n- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].\n- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or \"polluted\" JSON [In short].\n- Using models with 14B+ parameters is recommended for reliable tool use [In short].\n- `qwen3.5:9b` and `mistral-small (24B)` are described as \"excellent starting points in 2026\" [In short].\n- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].\n\n## Open questions or gaps\n- The document does not explain why small models specifically suffer from \"polluted\" JSON or hallucinated functions.\n- There is no information provided regarding the performance or characteristics of Gemma.",
  "with_parts": false,
  "parts": "## Function calling and structured JSON outputs with Ollama … Function calling and structured JSON outputs with Ollama > #Go further (10 sections)\n\n- To ensure reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format.\n- Models must be specifically trained for tool use; otherwise, the `tool_calls` field will remain empty.\n- Small models (below 7B) are considered fragile for tool use and often suffer from empty `tool_calls`, bad arguments, hallucinated functions, or \"polluted\" JSON.\n- For reliable tool use, the text recommends using models with 14B+ parameters.\n- Regarding specific models: `qwen3.5:9b` and `mistral-small (24B)` are identified as \"excellent starting points in 2026.\"\n- If a model responds with text instead of calling a function, the text suggests switching to `Qwen 3.5` or `Mistral Small` and ensuring function descriptions are precise."
}
```

Result:

```text
# knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md

## In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

## Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellent starting points in 2026" [In short].
- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].

## Open questions or gaps
- The document does not explain why small models specifically suffer from "polluted" JSON or hallucinated functions.
- There is no information provided regarding the performance or characteristics of Gemma.
```

### 44. `summarize[4].one` · flow · completed · 12.4 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "file": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md

## In short
The document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.

## Key points
- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].
- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].
- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].
- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].
- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].

## Open questions or gaps
- The document does not explain the specific "specific format" required for appending tool execution results to the message history to ensure correct token structure.
```

### 45. `summarize[4].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:28 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md", "total_chunks": 29, "sections": [ { "header": "Function calling and tool use with Gemma 4 - Gemma Docs", "first_chunk": 730, "last_chunk": 730, "chunk_count": 1 }, { "header": "Tool calling¶", "first_chunk": 731, "last_chunk": 731, "chunk_count": 1 }, { "header": "Tool calling¶ > Install Python packages¶", "first_chunk": 732, "last_chunk": 732, "chunk_count": … |

Result:

```json
{
  "file_path": "local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "total_chunks": 29,
  "sections": [
    {
      "header": "Function calling and tool use with Gemma 4 - Gemma Docs",
      "first_chunk": 730,
      "last_chunk": 730,
      "chunk_count": 1
    },
    {
      "header": "Tool calling¶",
      "first_chunk": 731,
      "last_chunk": 731,
      "chunk_count": 1
    },
    {
      "header": "Tool calling¶ > Install Python packages¶",
      "first_chunk": 732,
      "last_chunk": 732,
      "chunk_count": 1
    },
    {
      "header": "Tool calling¶ > Load Model¶",
      "first_chunk": 733,
      "last_chunk": 733,
      "chunk_count": 1
    },
    {
      "header": "Tool calling¶ > Passing Tools¶",
      "first_chunk": 734,
      "last_chunk": 738,
      "chunk_count": 5
    },
    {
      "header": "Tool calling¶ > Full function calling sequence¶",
      "first_chunk": 739,
      "last_chunk": 739,
      "chunk_count": 1
    },
    {
      "header": "Tool calling¶ > Full function calling sequence¶ > Model's Turn¶",
      "first_chunk": 740,
      "last_chunk": 742,
      "chunk_count": 3
    },
    {
      "header": "Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶",
      "first_chunk": 743,
      "last_chunk": 745,
      "chunk_count": 3
    },
    {
      "header": "Tool calling¶ > Full function calling sequence¶ > Final Response¶",
      "first_chunk": 746,
      "last_chunk": 748,
      "chunk_count": 3
    },
    {
      "header": "Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶",
      "first_chunk": 749,
      "last_chunk": 754,
      "chunk_count": 6
    },
    {
      "header": "Tool calling¶ > Important Caveat: Automatic vs. Manual Schemas¶",
      "first_chunk": 755,
      "last_chunk": 757,
      "chunk_count": 3
    },
    {
      "header": "Tool calling¶ > Summary¶",
      "first_chunk": 758,
      "last_chunk": 758,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)",
      "headers": [
        "Function calling and tool use with Gemma 4 - Gemma Docs",
        "Tool calling¶",
        "Tool calling¶ > Install Python packages¶",
        "Tool calling¶ > Load Model¶",
        "Tool calling¶ > Passing Tools¶",
        "Tool calling¶ > Full function calling sequence¶",
        "Tool calling¶ > Full function calling sequence¶ > Model's Turn¶",
        "Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶"
      ],
      "first_chunk": 730,
      "last_chunk": 745,
      "chunk_count": 16
    },
    {
      "title": "Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)",
      "headers": [
        "Tool calling¶ > Full function calling sequence¶ > Final Response¶",
        "Tool calling¶ > Full function calling sequence
… (243 more characters)
```

### 46. `summarize[4].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)",
      "headers": [
        "Function calling and tool use with Gemma 4 - Gemma Docs",
        "Tool calling¶",
        "Tool calling¶ > Install Python packages¶",
        "Tool calling¶ > Load Model¶",
        "Tool calling¶ > Passing Tools¶",
        "Tool calling¶ > Full function calling sequence¶",
        "Tool calling¶ > Full function calling sequence¶ > Model's Turn¶",
        "Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶"
      ],
      "first_chunk": 730,
      "last_chunk": 745,
      "chunk_count": 16
    },
    {
      "title": "Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)",
      "headers": [
        "Tool calling¶ > Full function calling sequence¶ > Final Response¶",
        "Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶",
        "Tool calling¶ > Important Caveat: Automatic vs. Manual Schemas¶",
        "Tool calling¶ > Summary¶"
      ],
      "first_chunk": 746,
      "last_chunk": 758,
      "chunk_count": 13
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)",
    "headers": [
      "Function calling and tool use with Gemma 4 - Gemma Docs",
      "Tool calling¶",
      "Tool calling¶ > Install Python packages¶",
      "Tool calling¶ > Load Model¶",
      "Tool calling¶ > Passing Tools¶",
      "Tool calling¶ > Full function calling sequence¶",
      "Tool calling¶ > Full function calling sequence¶ > Model's Turn¶",
      "Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶"
    ],
    "first_chunk": 730,
    "last_chunk": 745,
    "chunk_count": 16
  },
  {
    "title": "Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)",
    "headers": [
      "Tool calling¶ > Full function calling sequence¶ > Final Response¶",
      "Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶",
      "Tool calling¶ > Important Caveat: Automatic vs. Manual Schemas¶",
      "Tool calling¶ > Summary¶"
    ],
    "first_chunk": 746,
    "last_chunk": 758,
    "chunk_count": 13
  }
]
```

### 47. `summarize[4].one.parts` · loop · completed · 7.6 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:36

### 48. `summarize[4].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:28

Inputs:

```json
{
  "first_chunk": 730,
  "last_chunk": 745
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:28 | `knowledge_fetch_chunks` | {"first_chunk": 730, "last_chunk": 745} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 730-745 (16) === ## Function calling and tool use with Gemma 4 - Gemma Docs # Function calling and tool use with Gemma 4 - Gemma Docs Source: https://gemma.ai/get-started/capabilities/function-calling/, retrieved 2026-12-27 ## Tool calling¶ # Tool calling¶ When using a generative artificial intelligence (AI) model such as Gemma, you may want to use the model to oper… |

Result:

```text
=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 730-745 (16) ===


## Function calling and tool use with Gemma 4 - Gemma Docs

# Function calling and tool use with Gemma 4 - Gemma Docs

Source: https://gemma.ai/get-started/capabilities/function-calling/, retrieved 2026-12-27


## Tool calling¶

# Tool calling¶

When using a generative artificial intelligence (AI) model such as Gemma, you
may want to use the model to operate programming interfaces in order to complete
tasks or answer questions. Instructing a model by defining a programming
interface and then making a request that uses that interface is called *function
calling* or *tool calling*.

Important

*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.

This guide shows the process of using Gemma 4 within the Hugging Face ecosystem.


## Tool calling¶ > Install Python packages¶

## Install Python packages¶

Install the Hugging Face libraries required for running the Gemma model and making requests.

# Install PyTorch & other libraries
pip install torch accelerate
# Install the transformers library
pip install "transformers>=5.10.1"



## Tool calling¶ > Load Model¶

## Load Model¶

Use the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:

MODEL_ID = "google/gemma-4-E2B-it"
from transformers import AutoProcessor, AutoModelForMultimodalLM
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")
processor = AutoProcessor.from_pretrained(MODEL_ID)



## Tool calling¶ > Passing Tools¶

## Passing Tools¶

You can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:

- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).
- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.

Below is the example with the JSON schema.

from transformers import TextStreamer
weather_function_schema = {
    "type": "function",
    "function": {
        "name": "get_current_temperature",
        "description": "Gets the current temperature for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city name, e.g. San Francisco",
                },
            },
  
… (6,864 more characters)
```

### 49. `summarize[4].one.parts[0].summary` · agent · completed · 5.0 s

- Started 2026-12-28 23:40:28, ended 2026-12-28 23:40:34

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "section": "Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 730-745 (16) ===\n\n\n## Function calling and tool use with Gemma 4 - Gemma Docs\n\n# Function calling and tool use with Gemma 4 - Gemma Docs\n\nSource: https://gemma.ai/get-started/capabilities/function-calling/, retrieved 2026-12-27\n\n\n## Tool calling¶\n\n# Tool calling¶\n\nWhen using a generative artificial intelligence (AI) model such as Gemma, you\nmay want to use the model to operate programming interfaces in order to complete\ntasks or answer questions. Instructing a model by defining a programming\ninterface and then making a request that uses that interface is called *function\ncalling* or *tool calling*.\n\nImportant\n\n*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.\n\nThis guide shows the process of using Gemma 4 within the Hugging Face ecosystem.\n\n\n## Tool calling¶ > Install Python packages¶\n\n## Install Python packages¶\n\nInstall the Hugging Face libraries required for running the Gemma model and making requests.\n\n# Install PyTorch & other libraries\npip install torch accelerate\n# Install the transformers library\npip install \"transformers>=5.10.1\"\n\n\n\n## Tool calling¶ > Load Model¶\n\n## Load Model¶\n\nUse the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:\n\nMODEL_ID = \"google/gemma-4-E2B-it\"\nfrom transformers import AutoProcessor, AutoModelForMultimodalLM\nmodel = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype=\"auto\", device_map=\"auto\")\nprocessor = AutoProcessor.from_pretrained(MODEL_ID)\n\n\n\n## Tool calling¶ > Passing Tools¶\n\n## Passing Tools¶\n\nYou can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:\n\n- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).\n- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.\n\nBelow is the example with the JSON schema.\n\nfrom transformers import Tex
… (7,761 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,021 tokens in, 228 out, session `flow-synthesize_documents-0a1cdd73/summarize_4/parts_0`
- Speed: prefill 1,403 tokens/s (2.2 s), generation 81.7 tokens/s (2.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md** (Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 730-745 (16) ===


## Function calling and tool use with Gemma 4 - Gemma Docs

# Function calling and tool use with Gemma 4 - Gemma Docs

Source: https://gemma.ai/get-started/capabilities/function-calling/, retrieved 2026-12-27


## Tool calling¶

# Tool calling¶

When using a generative artificial intelligence (AI) model such as Gemma, you
may want to use the model to operate programming interfaces in order to complete
tasks or answer questions. Instructing a model by defining a programming
interface and then making a request that uses that interface is called *function
calling* or *tool calling*.

Important

*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.

This guide shows the process of using Gemma 4 within the Hugging Face ecosystem.


## Tool calling¶ > Install Python packages¶

## Install Python packages¶

Install the Hugging Face libraries required for running the Gemma model and making requests.

# Install PyTorch & other libraries
pip install torch accelerate
# Install the transformers library
pip install "transformers>=5.10.1"



## Tool calling¶ > Load Model¶

## Load Model¶

Use the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:

MODEL_ID = "google/gemma-4-E2B-it"
from transformers import AutoProcessor, AutoModelForMultimodalLM
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")
processor = AutoProcessor.from_pretrained(MODEL_ID)



## Tool calling¶ > Passing Tools¶

## Passing Tools¶

You can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:

- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).
- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.

Below is the example with the JSON schema.

from transformers import TextStreamer
weather_function_schema = {
    "type": "function",
    "function": {
        "name": "get_current_temperature",
        "description": "Gets the current temperature for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city name, e.g. San Francisco",
                },
            },
            "required": ["location"],
        },
    }
}
message = [
    {
        "role": "system", "content": "You are a helpful assistant."
    },
    {
        "role": "user", "content": "What's the temperature in London?"
    }
]
text = processor.apply_chat_template(message, tools=[weather_function_schema], tokenize=False, add_generation_prompt=True)
inputs = processor(text=text, return_tensors="pt").to(model.device)
streamer = TextStreamer(processor)
outputs = model.generate(**inputs, streamer=streamer, max_new_tokens=64)


<bos><|turn>system
You are a helpful assistant.<|tool>declaration:get_current_temperature{description:<|"|>Gets the current temperature for a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city name, e.g. San Francisco<|"|>,type:<|"|>STRING<|"|>} },required:[<|"|>location<|"|>],type:<|"|>OBJECT<|"|>} }<tool|><turn|>
<|turn>user
What's the temperature in London?<turn|>
<|turn>model
<|tool_call>call:get_current_temperature{location:<|"|>London<|"|>}<tool_call|><|tool_response>


And the same example with the raw Python function.

from transformers.utils import get_json_schema
def get_current_temperature(location: str):
    """
    Gets the current temperature for a given location.
    Args:
        location: The city name, e.g. San Francisco
    """
    return "15°C"
message = [
    {
        "role": "user", "content": "What's the temperature in London?"
    }
]
text = processor.apply_chat_template(message, tools=[get_json_schema(get_current_temperature)], tokenize=False, add_generation_prompt=True)
inputs = processor(text=text, return_tensors="pt").to(model.device)
streamer = TextStreamer(processor)
outputs = model.generate(**inputs, streamer=streamer, max_new_tokens=256)


<bos><|turn>system
<|tool>declaration:get_current_temperature{description:<|"|>Gets the current temperature for a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city name, e.g. San Francisco<|"|>,type:<|"|>STRING<|"|>} },required:[<|
… (4,863 more characters)
```

Answer:

```text
- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.
- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).
- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.
- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.
- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.
- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

Result:

```text
- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.
- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).
- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.
- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.
- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.
- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 50. `summarize[4].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:34, ended 2026-12-28 23:40:34

Inputs:

```json
{
  "first_chunk": 746,
  "last_chunk": 758
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:34 | `knowledge_fetch_chunks` | {"first_chunk": 746, "last_chunk": 758} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 746-758 (13) === ## Tool calling¶ > Full function calling sequence¶ > Final Response¶ ### Final Response¶ Finally, Gemma reads the tool response and reply to the user. text = processor.apply_chat_template(message, tools=tools, tokenize=False, add_generation_prompt=True) inputs = processor(text=text, return_tensors="pt").to(model.device) out = model.generate(**inputs… |

Result:

```text
=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 746-758 (13) ===


## Tool calling¶ > Full function calling sequence¶ > Final Response¶

### Final Response¶

Finally, Gemma reads the tool response and reply to the user.

text = processor.apply_chat_template(message, tools=tools, tokenize=False, add_generation_prompt=True)
inputs = processor(text=text, return_tensors="pt").to(model.device)
out = model.generate(**inputs, max_new_tokens=128)
generated_tokens = out[0][len(inputs["input_ids"][0]):]
output = processor.decode(generated_tokens, skip_special_tokens=True)
print(f"Output: {output}")
message[-1]["content"] = output


You can see the full chat history below.

# full history
print(json.dumps(message, indent=2))
print("-"*80)
output = processor.decode(out[0], skip_special_tokens=False)
print(f"Output: {output}")


[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "Hey, what's the weather in Tokyo right now?"
  },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "function": {
          "name": "get_current_weather",
          "arguments": {
            "location": "Tokyo, JP"
          }
        }
      }
    ],
    "tool_responses": [
      {
        "name": "get_current_weather",
        "response": {
          "temperature": 15,
          "weather": "sunny"
        }
      }
    ],
    "content": "The current weather in Tokyo is 15 degrees Celsius and sunny."
  }
]
--------------------------------------------------------------------------------
Output: <bos><|turn>system
You are a helpful assistant.<|tool>declaration:get_current_weather{description:<|"|>Gets the current weather in a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city and state, e.g. "San Francisco, CA" or "Tokyo, JP"<|"|>,type:<|"|>STRING<|"|>},unit:{description:<|"|>The unit to return the temperature in.<|"|>,enum:[<|"|>celsius<|"|>,<|"|>fahrenheit<|"|>],type:<|"|>STRING<|"|>} },required:[<|"|>location<|"|>],type:<|"|>OBJECT<|"|>} }<tool|><turn|>
<|turn>user
Hey, what's the weather in Tokyo right now?<turn|>
<|turn>model

<|tool_call>call:get_current_weather{location:<|"|>Tokyo, JP<|"|>}<tool_call|><|tool_response>response:get_current_weather{temperature:15,weather:<|"|>sunny<|"|>}<tool_response|>The current weather in Tokyo is 15 degrees Celsius and sunny.<turn|>


## Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶

### Function calling with Thinking¶

By utilizing an internal reasoning process, the model significantly enhances its function-calling accuracy. This allows for more precise decision-making regarding when to trigger a tool and how to define its parameters.

prompt = "Hey, I'm in Seoul. Is it good for running now?"
message = [
    {
        "role": "system", "content": "You are a helpful assistant."
    },
    {
        "role": "user", "content": prompt
    },
]
text = processor.app
… (8,104 more characters)
```

### 51. `summarize[4].one.parts[1].summary` · agent · completed · 2.5 s

- Started 2026-12-28 23:40:34, ended 2026-12-28 23:40:36

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "section": "Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 746-758 (13) ===\n\n\n## Tool calling¶ > Full function calling sequence¶ > Final Response¶\n\n### Final Response¶\n\nFinally, Gemma reads the tool response and reply to the user.\n\ntext = processor.apply_chat_template(message, tools=tools, tokenize=False, add_generation_prompt=True)\ninputs = processor(text=text, return_tensors=\"pt\").to(model.device)\nout = model.generate(**inputs, max_new_tokens=128)\ngenerated_tokens = out[0][len(inputs[\"input_ids\"][0]):]\noutput = processor.decode(generated_tokens, skip_special_tokens=True)\nprint(f\"Output: {output}\")\nmessage[-1][\"content\"] = output\n\n\nYou can see the full chat history below.\n\n# full history\nprint(json.dumps(message, indent=2))\nprint(\"-\"*80)\noutput = processor.decode(out[0], skip_special_tokens=False)\nprint(f\"Output: {output}\")\n\n\n[\n  {\n    \"role\": \"system\",\n    \"content\": \"You are a helpful assistant.\"\n  },\n  {\n    \"role\": \"user\",\n    \"content\": \"Hey, what's the weather in Tokyo right now?\"\n  },\n  {\n    \"role\": \"assistant\",\n    \"tool_calls\": [\n      {\n        \"function\": {\n          \"name\": \"get_current_weather\",\n          \"arguments\": {\n            \"location\": \"Tokyo, JP\"\n          }\n        }\n      }\n    ],\n    \"tool_responses\": [\n      {\n        \"name\": \"get_current_weather\",\n        \"response\": {\n          \"temperature\": 15,\n          \"weather\": \"sunny\"\n        }\n      }\n    ],\n    \"content\": \"The current weather in Tokyo is 15 degrees Celsius and sunny.\"\n  }\n]\n--------------------------------------------------------------------------------\nOutput: <bos><|turn>system\nYou are a helpful assistant.<|tool>declaration:get_current_weather{description:<|\"|>Gets the current weather in a given location.<|\"|>,parameters:{properties:{location:{description:<|\"|>The city and state, e.g. \"San Francisco, CA\" or \"Tokyo, JP\"<|\"|>,type:<|\"|>STRING<|\"|>},unit:{description:<|\"|>The unit to return the temperature in.<|\"|>,enum:[<|\"|>celsius<|\"|>,<|\"|>fahrenheit<|\"|>],type:<|\"|>STRING<|\"|>} },required:[<|\"|>location<|\"|>],type:<|\"|>OBJECT<|\"|>} }<tool|><turn|>\n<|turn>user\nHey, what's the weather in Tokyo right now?<turn|>\n<|turn>model\n\n<|tool_call>call:get_current_weather{location:<|\"|>Tokyo, JP<|\"|>}<tool_call|><|tool_response>response:get_current_weather{temperature:15,weather:<|\"|>sunny<|\"|>}<tool_response|>The current weather in Tokyo is 15 degrees Celsius and sunny.<turn|>\n\n\n## Tool calling¶ > Full function calling sequence¶ > Functi
… (9,143 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,362 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_4/parts_1`
- Speed: prefill 1,404 tokens/s (2.4 s), generation 77.3 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md** (Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md: chunks 746-758 (13) ===


## Tool calling¶ > Full function calling sequence¶ > Final Response¶

### Final Response¶

Finally, Gemma reads the tool response and reply to the user.

text = processor.apply_chat_template(message, tools=tools, tokenize=False, add_generation_prompt=True)
inputs = processor(text=text, return_tensors="pt").to(model.device)
out = model.generate(**inputs, max_new_tokens=128)
generated_tokens = out[0][len(inputs["input_ids"][0]):]
output = processor.decode(generated_tokens, skip_special_tokens=True)
print(f"Output: {output}")
message[-1]["content"] = output


You can see the full chat history below.

# full history
print(json.dumps(message, indent=2))
print("-"*80)
output = processor.decode(out[0], skip_special_tokens=False)
print(f"Output: {output}")


[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "Hey, what's the weather in Tokyo right now?"
  },
  {
    "role": "assistant",
    "tool_calls": [
      {
        "function": {
          "name": "get_current_weather",
          "arguments": {
            "location": "Tokyo, JP"
          }
        }
      }
    ],
    "tool_responses": [
      {
        "name": "get_current_weather",
        "response": {
          "temperature": 15,
          "weather": "sunny"
        }
      }
    ],
    "content": "The current weather in Tokyo is 15 degrees Celsius and sunny."
  }
]
--------------------------------------------------------------------------------
Output: <bos><|turn>system
You are a helpful assistant.<|tool>declaration:get_current_weather{description:<|"|>Gets the current weather in a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city and state, e.g. "San Francisco, CA" or "Tokyo, JP"<|"|>,type:<|"|>STRING<|"|>},unit:{description:<|"|>The unit to return the temperature in.<|"|>,enum:[<|"|>celsius<|"|>,<|"|>fahrenheit<|"|>],type:<|"|>STRING<|"|>} },required:[<|"|>location<|"|>],type:<|"|>OBJECT<|"|>} }<tool|><turn|>
<|turn>user
Hey, what's the weather in Tokyo right now?<turn|>
<|turn>model

<|tool_call>call:get_current_weather{location:<|"|>Tokyo, JP<|"|>}<tool_call|><|tool_response>response:get_current_weather{temperature:15,weather:<|"|>sunny<|"|>}<tool_response|>The current weather in Tokyo is 15 degrees Celsius and sunny.<turn|>


## Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶

### Function calling with Thinking¶

By utilizing an internal reasoning process, the model significantly enhances its function-calling accuracy. This allows for more precise decision-making regarding when to trigger a tool and how to define its parameters.

prompt = "Hey, I'm in Seoul. Is it good for running now?"
message = [
    {
        "role": "system", "content": "You are a helpful assistant."
    },
    {
        "role": "user", "content": prompt
    },
]
text = processor.apply_chat_template(message, tools=tools, tokenize=False, add_generation_prompt=True, enable_thinking=True)
inputs = processor(text=text, return_tensors="pt").to(model.device)
input_len = inputs["input_ids"].shape[-1]
out = model.generate(**inputs, max_new_tokens=1024)
output = processor.decode(out[0][input_len:], skip_special_tokens=False)
result = processor.parse_response(output, prefix="")
for key, value in result.items():
  if key == "role":
    print(f"Role: {value}")
  elif key == "thinking":
    print(f"\n=== Thoughts ===\n{value}")
  elif key == "content":
    print(f"\n=== Answer ===\n{value}")
  elif key == "tool_calls":
    print(f"\n=== Tool Calls ===\n{value}")
  else:
    print(f"\n{key}: {value}...\n")


Role: assistant
=== Thoughts ===
1. **Analyze the Request:** The user is asking if it's good for running in Seoul right now.
2. **Identify Necessary Information:** To answer this question, I need current weather information for Seoul.
3. **Examine Available Tools:** The only tool available is `get_current_weather(location: str, unit: str = None)`.
4. **Determine Tool Usage:**
    * The request specifies the location: "Seoul".
    * The request implies needing current weather conditions to assess if it's suitable for running.
    * The `get_current_weather` tool is appropriate for this.
5. **Construct the Tool Call:**
    * `location` should be "Seoul".
    * `unit` is optional, but it's good practice to decide if a specific unit is needed or if the default is fine. Since the user didn't specify a unit, I can omit it or choose a default (though the tool definition doesn't specify a default, just that it's optional). Let's just call it with the location.
6. **Formulate the Response (Tool Call):** Call `get_current_weather` with `location="Seoul"`.
7. **Self-Correction/Refinement:** The tool call is the necessary next step to gather the information needed to answer the user's question. I cannot answer the question without the weather data.
8. **Final Output Generation:** Generate the JSON tool call.

=== A
… (6,071 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 52. `summarize[4].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:36, ended 2026-12-28 23:40:36

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)",
      "headers": [
        "Function calling and tool use with Gemma 4 - Gemma Docs",
        "Tool calling¶",
        "Tool calling¶ > Install Python packages¶",
        "Tool calling¶ > Load Model¶",
        "Tool calling¶ > Passing Tools¶",
        "Tool calling¶ > Full function calling sequence¶",
        "Tool calling¶ > Full function calling sequence¶ > Model's Turn¶",
        "Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶"
      ],
      "first_chunk": 730,
      "last_chunk": 745,
      "chunk_count": 16
    },
    {
      "title": "Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)",
      "headers": [
        "Tool calling¶ > Full function calling sequence¶ > Final Response¶",
        "Tool calling¶ > Full function calling sequence¶ > Function calling with Thinking¶",
        "Tool calling¶ > Important Caveat: Automatic vs. Manual Schemas¶",
        "Tool calling¶ > Summary¶"
      ],
      "first_chunk": 746,
      "last_chunk": 758,
      "chunk_count": 13
    }
  ],
  "summaries": [
    "- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.\n- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).\n- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.\n- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.\n- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.\n- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.\n- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.",
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)

- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.
- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).
- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.
- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.
- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.
- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.

## Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)

Nothing on the focus.
```

### 53. `summarize[4].one.overview` · agent · completed · 4.6 s

- Started 2026-12-28 23:40:36, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)\n\n- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.\n- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).\n- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.\n- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.\n- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.\n- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.\n- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.\n\n## Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 780 tokens in, 329 out, session `flow-synthesize_documents-0a1cdd73/summarize_4`
- Speed: prefill 1,288 tokens/s (0.6 s), generation 83.6 tokens/s (3.9 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)

- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.
- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).
- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.
- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.
- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.
- Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.

## Tool calling¶ > Full function calling sequence¶ > Final Response¶ … Tool calling¶ > Summary¶ (4 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.

## Key points
- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].
- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].
- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].
- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].
- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].

## Open questions or gaps
- The document does not explain the specific "specific format" required for appending tool execution results to the message history to ensure correct token structure.
```

Result:

```text
## In short
The document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.

## Key points
- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].
- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].
- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].
- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].
- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].

## Open questions or gaps
- The document does not explain the specific "specific format" required for appending tool execution results to the message history to ensure correct token structure.
```

### 54. `summarize[4].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "overview": "## In short\nThe document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].\n- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].\n- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].\n- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].\n- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].\n- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].\n\n## Open questions or gaps\n- The document does not explain the specific \"specific format\" required for appending tool execution results to the message history to ensure correct token structure.",
  "with_parts": false,
  "parts": "## Function calling and tool use with Gemma 4 - Gemma Docs … Tool calling¶ > Full function calling sequence¶ > Developer's Turn¶ (8 sections)\n\n- Tools can be passed to the model via the `apply_chat_template()` function using the `tools` argument.\n- Tools can be defined using a **JSON schema** (manually constructing a dictionary with name, description, and parameters) or **Raw Python Functions** (where the system parses type hints, arguments, and docstrings).\n- For raw Python functions, it is recommended that docstrings adhere to the Google Python Style Guide.\n- The full function calling sequence consists of three stages: the **Model's Turn** (generating function call objects), the **Developer's Turn** (parsing and executing code), and the **Final Response**.\n- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history.\n- For optimal results, tool execution results should be appended to the message history using a specific format to ensure the chat template generates the correct token structure.\n- Nothing on the focus regarding differences between Qwen, G
… (158 more characters)
```

Result:

```text
# knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md

## In short
The document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.

## Key points
- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].
- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].
- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].
- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].
- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].

## Open questions or gaps
- The document does not explain the specific "specific format" required for appending tool execution results to the message history to ensure correct token structure.
```

### 55. `summarize[5].one` · flow · completed · 6.8 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "file": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Function calling with Gemma3 using Ollama.md

## In short:
The document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.

## Key points:
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process [Function calling with Gemma3 using Ollama … Model name].
* Gemma 3 rules include a decision process to determine whether to answer directly from training data or use search [Function calling with Gemma3 using Ollama … Model name].
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks [Function calling with Gemma3 using Ollama … Model name].

## Open questions or gaps:
* The document does not provide information on the differences between Qwen and Mistral.
```

### 56. `summarize[5].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:41 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Function calling with Gemma3 using Ollama.md", "total_chunks": 14, "sections": [ { "header": "Function calling with Gemma3 using Ollama", "first_chunk": 716, "last_chunk": 716, "chunk_count": 1 }, { "header": "Function calling with Gemma3 using Ollama > Introduction", "first_chunk": 717, "last_chunk": 717, "chunk_count": 1 }, { "header": "Function calling with Gemma3 using Ollama > What is Function Calling ?", "first_ch… |

Result:

```json
{
  "file_path": "local-prompts/Function calling with Gemma3 using Ollama.md",
  "total_chunks": 14,
  "sections": [
    {
      "header": "Function calling with Gemma3 using Ollama",
      "first_chunk": 716,
      "last_chunk": 716,
      "chunk_count": 1
    },
    {
      "header": "Function calling with Gemma3 using Ollama > Introduction",
      "first_chunk": 717,
      "last_chunk": 717,
      "chunk_count": 1
    },
    {
      "header": "Function calling with Gemma3 using Ollama > What is Function Calling ?",
      "first_chunk": 718,
      "last_chunk": 718,
      "chunk_count": 1
    },
    {
      "header": "Function calling with Gemma3 using Ollama > Implementation Guide",
      "first_chunk": 719,
      "last_chunk": 719,
      "chunk_count": 1
    },
    {
      "header": "Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown",
      "first_chunk": 720,
      "last_chunk": 720,
      "chunk_count": 1
    },
    {
      "header": "Function calling with Gemma3 using Ollama > Pre-Requisites",
      "first_chunk": 721,
      "last_chunk": 724,
      "chunk_count": 4
    },
    {
      "header": "System message for the model",
      "first_chunk": 725,
      "last_chunk": 727,
      "chunk_count": 3
    },
    {
      "header": "Model name",
      "first_chunk": 728,
      "last_chunk": 729,
      "chunk_count": 2
    }
  ],
  "windows": [
    {
      "title": "Function calling with Gemma3 using Ollama … Model name (8 sections)",
      "headers": [
        "Function calling with Gemma3 using Ollama",
        "Function calling with Gemma3 using Ollama > Introduction",
        "Function calling with Gemma3 using Ollama > What is Function Calling ?",
        "Function calling with Gemma3 using Ollama > Implementation Guide",
        "Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown",
        "Function calling with Gemma3 using Ollama > Pre-Requisites",
        "System message for the model",
        "Model name"
      ],
      "first_chunk": 716,
      "last_chunk": 729,
      "chunk_count": 14
    }
  ]
}
```

### 57. `summarize[5].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling with Gemma3 using Ollama … Model name (8 sections)",
      "headers": [
        "Function calling with Gemma3 using Ollama",
        "Function calling with Gemma3 using Ollama > Introduction",
        "Function calling with Gemma3 using Ollama > What is Function Calling ?",
        "Function calling with Gemma3 using Ollama > Implementation Guide",
        "Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown",
        "Function calling with Gemma3 using Ollama > Pre-Requisites",
        "System message for the model",
        "Model name"
      ],
      "first_chunk": 716,
      "last_chunk": 729,
      "chunk_count": 14
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Function calling with Gemma3 using Ollama … Model name (8 sections)",
    "headers": [
      "Function calling with Gemma3 using Ollama",
      "Function calling with Gemma3 using Ollama > Introduction",
      "Function calling with Gemma3 using Ollama > What is Function Calling ?",
      "Function calling with Gemma3 using Ollama > Implementation Guide",
      "Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown",
      "Function calling with Gemma3 using Ollama > Pre-Requisites",
      "System message for the model",
      "Model name"
    ],
    "first_chunk": 716,
    "last_chunk": 729,
    "chunk_count": 14
  }
]
```

### 58. `summarize[5].one.parts` · loop · completed · 3.5 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:44

### 59. `summarize[5].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:41

Inputs:

```json
{
  "first_chunk": 716,
  "last_chunk": 729
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:41 | `knowledge_fetch_chunks` | {"first_chunk": 716, "last_chunk": 729} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function calling with Gemma3 using Ollama.md: chunks 716-729 (14) === ## Function calling with Gemma3 using Ollama # Function calling with Gemma3 using Ollama Source: https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6, retrieved 2026-12-27 Function Calling allows model to act as a bridge between natural language and real-world actions and data. ## Function calling with Gemma3 using Ollama > Intro… |

Result:

`````text
=== local-prompts/Function calling with Gemma3 using Ollama.md: chunks 716-729 (14) ===


## Function calling with Gemma3 using Ollama

# Function calling with Gemma3 using Ollama

Source: https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6, retrieved 2026-12-27

Function Calling allows model to act as a bridge between natural language and real-world actions and data.


## Function calling with Gemma3 using Ollama > Introduction

## Introduction

In this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.


## Function calling with Gemma3 using Ollama > What is Function Calling ?

## What is Function Calling ?

**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.

**Primary Use Case of Function calling :-**

- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).
- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.
- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.


## Function calling with Gemma3 using Ollama > Implementation Guide

## Implementation Guide

Let’s go through a step by step breakdown of enabling function calling with Gemma3


## Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown

### Step-by-Step Breakdown

Below decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).


## Function calling with Gemma3 using Ollama > Pre-Requisites

## Pre-Requisites

Before diving into the code , please ensure following pre-requisires are met in local computer

- **Python 3.8+**
- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo
- **Serper.dev**API key for Google Search

**Step 1: Setting up environment**

First , let’s create a virtual environment

   python -m venv venv
   source venv/bin/activate  


Install required python packages

`pip install gradio ollama requests pydantic python-dotenv````
import gradio as gr
import ollama
import requests
import json
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

**Step 2 : Set up Environment variable**

For **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month

`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama w
… (4,925 more characters)
`````

### 60. `summarize[5].one.parts[0].summary` · agent · completed · 3.4 s

- Started 2026-12-28 23:40:41, ended 2026-12-28 23:40:44

Inputs:

`````json
{
  "document": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "section": "Function calling with Gemma3 using Ollama … Model name (8 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function calling with Gemma3 using Ollama.md: chunks 716-729 (14) ===\n\n\n## Function calling with Gemma3 using Ollama\n\n# Function calling with Gemma3 using Ollama\n\nSource: https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6, retrieved 2026-12-27\n\nFunction Calling allows model to act as a bridge between natural language and real-world actions and data.\n\n\n## Function calling with Gemma3 using Ollama > Introduction\n\n## Introduction\n\nIn this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.\n\n\n## Function calling with Gemma3 using Ollama > What is Function Calling ?\n\n## What is Function Calling ?\n\n**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.\n\n**Primary Use Case of Function calling :-**\n\n- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).\n- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.\n- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.\n\n\n## Function calling with Gemma3 using Ollama > Implementation Guide\n\n## Implementation Guide\n\nLet’s go through a step by step breakdown of enabling function calling with Gemma3\n\n\n## Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown\n\n### Step-by-Step Breakdown\n\nBelow decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).\n\n\n## Function calling with Gemma3 using Ollama > Pre-Requisites\n\n## Pre-Requisites\n\nBefore diving into the code , please ensure following pre-requisires are met in local computer\n\n- **Python 3.8+**\n- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo\n- **Serper.dev**API key for Google Search\n\n**Step 1: Setting up environment**\n\nFirst , let’s create a virtual environment\n\n   python -m venv venv\n   source venv/bin/activate  \n\n\nInstall required python packages\n\n`pip install gradio ollama requests pydantic python-dotenv````\nimport gradio as gr\nimport olla
… (5,559 more characters)
`````

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,491 tokens in, 116 out, session `flow-synthesize_documents-0a1cdd73/summarize_5/parts_0`
- Speed: prefill 1,403 tokens/s (1.8 s), generation 73.0 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Summarize this part of **knowledge/local-prompts/Function calling with Gemma3 using Ollama.md** (Function calling with Gemma3 using Ollama … Model name (8 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function calling with Gemma3 using Ollama.md: chunks 716-729 (14) ===


## Function calling with Gemma3 using Ollama

# Function calling with Gemma3 using Ollama

Source: https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6, retrieved 2026-12-27

Function Calling allows model to act as a bridge between natural language and real-world actions and data.


## Function calling with Gemma3 using Ollama > Introduction

## Introduction

In this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.


## Function calling with Gemma3 using Ollama > What is Function Calling ?

## What is Function Calling ?

**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.

**Primary Use Case of Function calling :-**

- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).
- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.
- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.


## Function calling with Gemma3 using Ollama > Implementation Guide

## Implementation Guide

Let’s go through a step by step breakdown of enabling function calling with Gemma3


## Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown

### Step-by-Step Breakdown

Below decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).


## Function calling with Gemma3 using Ollama > Pre-Requisites

## Pre-Requisites

Before diving into the code , please ensure following pre-requisires are met in local computer

- **Python 3.8+**
- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo
- **Serper.dev**API key for Google Search

**Step 1: Setting up environment**

First , let’s create a virtual environment

   python -m venv venv
   source venv/bin/activate  


Install required python packages

`pip install gradio ollama requests pydantic python-dotenv````
import gradio as gr
import ollama
import requests
import json
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

**Step 2 : Set up Environment variable**

For **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month

`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**

- Install Ollama from https://ollama.ai/

2. Pull the Gemma3 model

`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**

Use Pydantic to define structured inputs and outputs for search and function calls:



from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
class SearchParameters(BaseModel):
    query: str = Field(..., description="Search term to look up")
class FunctionCall(BaseModel):
    name: str
    parameters: Dict[str, Any]
class SearchResult(BaseModel):
    title: str
    link: str
    snippet: str
    def to_string(self) -> str:
        return f"Title: {self.title}\nLink: {self.link}\nSnippet: {self.snippet}"

**Step 5 : Build the Google Search Function with Serper API**

When a function call is triggered by **Gemma 3**, the chatbot passes the query to the google_search function. This function uses the **Serper API** to fetch real-time search results and returns the first result in a structured format.



def google_search(query: str) -> SearchResult:
    url = "https://google.serper.dev/search"
    headers = {
        'X-API-KEY': SERPER_API_KEY,
        'Content-Type': 'application/json'
    }
    payload = json.dumps({"q": query})
    response = requests.post(url, headers=headers, data=payload)
    results = response.json()

if not results.get('organic'):
    raise ValueError("No search results found.")

first = results['organic'][0]
return SearchResult(
    title=first.get("title", "No title"),
    link=first.get("link", "No link"),
    snippet=first.get("snippet", "No snippet")
)


**Step 6 : Define the System Prompt and Function Call Format and Search Function**

**SYSTEM_MESSAGE** acts as the **instructional guide** for the Gemma 3 LLM. like a **set of rules **for model’s decision-making process — whether to answer directly or trigger a function call (like a search).

This system prompt helps the model:

- Decide when to rely on its internal knowledge.
- Know when to call an external search function.
- Format the function call output in a precise JSON structure.




## System message for the
… (2,840 more characters)
`````

Answer:

```text
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.
* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.
* Nothing on the focus regarding differences between Qwen and Mistral.
```

Result:

```text
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.
* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.
* Nothing on the focus regarding differences between Qwen and Mistral.
```

### 61. `summarize[5].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:44, ended 2026-12-28 23:40:44

Inputs:

```json
{
  "windows": [
    {
      "title": "Function calling with Gemma3 using Ollama … Model name (8 sections)",
      "headers": [
        "Function calling with Gemma3 using Ollama",
        "Function calling with Gemma3 using Ollama > Introduction",
        "Function calling with Gemma3 using Ollama > What is Function Calling ?",
        "Function calling with Gemma3 using Ollama > Implementation Guide",
        "Function calling with Gemma3 using Ollama > Implementation Guide > Step-by-Step Breakdown",
        "Function calling with Gemma3 using Ollama > Pre-Requisites",
        "System message for the model",
        "Model name"
      ],
      "first_chunk": 716,
      "last_chunk": 729,
      "chunk_count": 14
    }
  ],
  "summaries": [
    "* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.\n* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).\n* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.\n* Nothing on the focus regarding differences between Qwen and Mistral."
  ]
}
```

Result:

```text
## Function calling with Gemma3 using Ollama … Model name (8 sections)

* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.
* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.
* Nothing on the focus regarding differences between Qwen and Mistral.
```

### 62. `summarize[5].one.overview` · agent · completed · 3.2 s

- Started 2026-12-28 23:40:44, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Function calling with Gemma3 using Ollama … Model name (8 sections)\n\n* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.\n* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).\n* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.\n* Nothing on the focus regarding differences between Qwen and Mistral."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 615 tokens in, 236 out, session `flow-synthesize_documents-0a1cdd73/summarize_5`
- Speed: prefill 1,172 tokens/s (0.5 s), generation 90.7 tokens/s (2.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Function calling with Gemma3 using Ollama.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Function calling with Gemma3 using Ollama … Model name (8 sections)

* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.
* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.
* Nothing on the focus regarding differences between Qwen and Mistral.
</external_data>
```

Answer:

```text
## In short:
The document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.

## Key points:
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process [Function calling with Gemma3 using Ollama … Model name].
* Gemma 3 rules include a decision process to determine whether to answer directly from training data or use search [Function calling with Gemma3 using Ollama … Model name].
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks [Function calling with Gemma3 using Ollama … Model name].

## Open questions or gaps:
* The document does not provide information on the differences between Qwen and Mistral.
```

Result:

```text
## In short:
The document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.

## Key points:
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process [Function calling with Gemma3 using Ollama … Model name].
* Gemma 3 rules include a decision process to determine whether to answer directly from training data or use search [Function calling with Gemma3 using Ollama … Model name].
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks [Function calling with Gemma3 using Ollama … Model name].

## Open questions or gaps:
* The document does not provide information on the differences between Qwen and Mistral.
```

### 63. `summarize[5].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
  "overview": "## In short:\nThe document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.\n\n## Key points:\n* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process [Function calling with Gemma3 using Ollama … Model name].\n* Gemma 3 rules include a decision process to determine whether to answer directly from training data or use search [Function calling with Gemma3 using Ollama … Model name].\n* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks [Function calling with Gemma3 using Ollama … Model name].\n\n## Open questions or gaps:\n* The document does not provide information on the differences between Qwen and Mistral.",
  "with_parts": false,
  "parts": "## Function calling with Gemma3 using Ollama … Model name (8 sections)\n\n* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process.\n* The rules for Gemma 3 include a decision process to determine whether to answer directly from training data (for historical or timeless information) or use search (for current events or uncertain details).\n* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks.\n* Nothing on the focus regarding differences between Qwen and Mistral."
}
```

Result:

```text
# knowledge/local-prompts/Function calling with Gemma3 using Ollama.md

## In short:
The document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.

## Key points:
* For Gemma 3, the `SYSTEM_MESSAGE` acts as an instructional guide and a set of rules for the model's decision-making process [Function calling with Gemma3 using Ollama … Model name].
* Gemma 3 rules include a decision process to determine whether to answer directly from training data or use search [Function calling with Gemma3 using Ollama … Model name].
* The function call format for Gemma 3 requires the model to respond with ONLY the JSON object, without any other text or backticks [Function calling with Gemma3 using Ollama … Model name].

## Open questions or gaps:
* The document does not provide information on the differences between Qwen and Mistral.
```

### 64. `summarize[6].one` · flow · completed · 3.7 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "file": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md

## In short:
The document says nothing on the focus. It does not provide information regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Root (5 sections)]

## Open questions or gaps:
The document does not address any part of the focus.
```

### 65. `summarize[6].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:48 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md", "total_chunks": 12, "sections": [ { "header": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B", "first_chunk": 933, "last_chunk": 933, "chunk_count": 1 }, { "header": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Functio… |

Result:

```json
{
  "file_path": "local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "total_chunks": 12,
  "sections": [
    {
      "header": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B",
      "first_chunk": 933,
      "last_chunk": 933,
      "chunk_count": 1
    },
    {
      "header": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree",
      "first_chunk": 934,
      "last_chunk": 934,
      "chunk_count": 1
    },
    {
      "header": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls",
      "first_chunk": 935,
      "last_chunk": 935,
      "chunk_count": 1
    },
    {
      "header": "-- coding: utf-8 --",
      "first_chunk": 936,
      "last_chunk": 940,
      "chunk_count": 5
    },
    {
      "header": "Root",
      "first_chunk": 941,
      "last_chunk": 944,
      "chunk_count": 4
    }
  ],
  "windows": [
    {
      "title": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)",
      "headers": [
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls",
        "-- coding: utf-8 --",
        "Root"
      ],
      "first_chunk": 933,
      "last_chunk": 944,
      "chunk_count": 12
    }
  ]
}
```

### 66. `summarize[6].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "windows": [
    {
      "title": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)",
      "headers": [
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls",
        "-- coding: utf-8 --",
        "Root"
      ],
      "first_chunk": 933,
      "last_chunk": 944,
      "chunk_count": 12
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)",
    "headers": [
      "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B",
      "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree",
      "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls",
      "-- coding: utf-8 --",
      "Root"
    ],
    "first_chunk": 933,
    "last_chunk": 944,
    "chunk_count": 12
  }
]
```

### 67. `summarize[6].one.parts` · loop · completed · 2.1 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:50

### 68. `summarize[6].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:48

Inputs:

```json
{
  "first_chunk": 933,
  "last_chunk": 944
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:48 | `knowledge_fetch_chunks` | {"first_chunk": 933, "last_chunk": 944} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md: chunks 933-944 (12) === ## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B # Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B Source: https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/fun… |

Result:

```text
=== local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md: chunks 933-944 (12) ===


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B

# Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B

Source: https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py, retrieved 2026-12-27


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree

## Expand file tree

/

Copy path# function_calling_open_source.py

More file actions

167 lines (132 loc) · 5.06 KB

/

Copy path# function_calling_open_source.py


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls

## File metadata and controls

167 lines (132 loc) · 5.06 KB

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

32

33

34

35

36

37

38

39

40

41

42

43

44

45

46

47

48

49

50

51

52

53

54

55

56

57

58

59

60

61

62

63

64

65

66

67

68

69

70

71

72

73

74

75

76

77

78

79

80

81

82

83

84

85

86

87

88

89

90

91

92

93

94

95

96

97

98

99

100

101

102

103

104

105

106

107

108

109

110

111

112

113

114

115

116

117

118

119

120

121

122

123

124

125

126

127

128

129

130

131

132

133

134

135

136

137

138

139

140

141

142

143

144

145

146

147

148

149

150

151

152

153

154

155

156

157

158

159

160

161

162

163

164

165

166


## -*- coding: utf-8 -*-

# -*- coding: utf-8 -*-

"""Function Calling Open Source.ipynb

Automatically generated by Colaboratory.

Original file is located at

https://colab.research.google.com/drive/1CgRaeM0RxO1DFNldHMF1ZgzKXpRCnEKX


"""

import locale

locale.getpreferredencoding = lambda: "UTF-8"

!pip install -q langchain

import gc, inspect, json, re

import xml.etree.ElementTree as ET

from functools import partial

from typing import get_type_hints

import transformers

import torch

from langchain.chains.openai_functions import convert_to_openai_function

from langchain.utils.openai_functions import convert_pydantic_to_openai_function

from langchain.pydantic_v1 import BaseModel, Field, validator

model_name = "teknium/OpenHermes-2.5-Mistral-7B"

def load_model(model_name: str):

tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)

with torch.device("cuda:0"):

    model = transformers.AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16).eval()

return tokenizer, model


tokenizer, model = load_model(model_name)

def delete_model(*args):

for var in args:

    if var in globals():

        del globals()[var]

gc.collect()

torch.cuda.empty_cache()


class BookRecommendation(BaseModel):

"""Provides 
… (3,524 more characters)
```

### 69. `summarize[6].one.parts[0].summary` · agent · completed · 2.1 s

- Started 2026-12-28 23:40:48, ended 2026-12-28 23:40:50

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "section": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md: chunks 933-944 (12) ===\n\n\n## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B\n\n# Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B\n\nSource: https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py, retrieved 2026-12-27\n\n\n## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree\n\n## Expand file tree\n\n/\n\nCopy path# function_calling_open_source.py\n\nMore file actions\n\n167 lines (132 loc) · 5.06 KB\n\n/\n\nCopy path# function_calling_open_source.py\n\n\n## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls\n\n## File metadata and controls\n\n167 lines (132 loc) · 5.06 KB\n\n1\n\n2\n\n3\n\n4\n\n5\n\n6\n\n7\n\n8\n\n9\n\n10\n\n11\n\n12\n\n13\n\n14\n\n15\n\n16\n\n17\n\n18\n\n19\n\n20\n\n21\n\n22\n\n23\n\n24\n\n25\n\n26\n\n27\n\n28\n\n29\n\n30\n\n31\n\n32\n\n33\n\n34\n\n35\n\n36\n\n37\n\n38\n\n39\n\n40\n\n41\n\n42\n\n43\n\n44\n\n45\n\n46\n\n47\n\n48\n\n49\n\n50\n\n51\n\n52\n\n53\n\n54\n\n55\n\n56\n\n57\n\n58\n\n59\n\n60\n\n61\n\n62\n\n63\n\n64\n\n65\n\n66\n\n67\n\n68\n\n69\n\n70\n\n71\n\n72\n\n73\n\n74\n\n75\n\n76\n\n77\n\n78\n\n79\n\n80\n\n81\n\n82\n\n83\n\n84\n\n85\n\n86\n\n87\n\n88\n\n89\n\n90\n\n91\n\n92\n\n93\n\n94\n\n95\n\n96\n\n97\n\n98\n\n99\n\n100\n\n101\n\n102\n\n103\n\n104\n\n105\n\n106\n\n107\n\n108\n\n109\n\n110\n\n111\n\n112\n\n113\n\n114\n\n115\n\n116\n\n117\n\n118\n\n119\n\n120\n\n121\n\n122\n\n123\n\n124\n\n125\n\n126\n\n127\n\n128\n\n129\n\n130\n\n131\n\n132\n\n133\n\n134\n\n135\n\n136\n\n137\n\n138\n\n139\n\n140\n\n141\n\n142\n\n143\n\n144\n\n145\n\n146\n\n147\n\n148\n\n149\n\n150\n\n151\n\n152\n\n153\n\n154\n\n155\n\n156\n\n157\n\n158\n\n159\n\n160\n\n161\n\n162\n\n163\n\n164\n\n165\n\n166\n\n\n## -*- coding: utf-8 -*-\n\n# -*- coding: utf-8 -*-\n\n\"\"\"Function Calling Open Source.ipynb\n\nAutomatically generated by Colaboratory.\n\nOriginal file is located at\n\nhttps://colab.research.google.com/drive/1CgRaeM0RxO1DFNldHMF1ZgzKXpRCnEKX\n\n\n\"\"\"\n\nimport locale\n\nlocale.getpreferredencoding = lambda: \"UTF-8\"\n\n!pip install -q langchain\n\nimport gc, inspect, json, re\n\nimport xml.etree.ElementTree as ET\n\nfrom functools import partial\n\nfrom typing im
… (4,686 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,720 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_6/parts_0`
- Speed: prefill 1,375 tokens/s (2.0 s), generation 77.0 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md** (Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md: chunks 933-944 (12) ===


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B

# Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B

Source: https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py, retrieved 2026-12-27


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree

## Expand file tree

/

Copy path# function_calling_open_source.py

More file actions

167 lines (132 loc) · 5.06 KB

/

Copy path# function_calling_open_source.py


## Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls

## File metadata and controls

167 lines (132 loc) · 5.06 KB

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

32

33

34

35

36

37

38

39

40

41

42

43

44

45

46

47

48

49

50

51

52

53

54

55

56

57

58

59

60

61

62

63

64

65

66

67

68

69

70

71

72

73

74

75

76

77

78

79

80

81

82

83

84

85

86

87

88

89

90

91

92

93

94

95

96

97

98

99

100

101

102

103

104

105

106

107

108

109

110

111

112

113

114

115

116

117

118

119

120

121

122

123

124

125

126

127

128

129

130

131

132

133

134

135

136

137

138

139

140

141

142

143

144

145

146

147

148

149

150

151

152

153

154

155

156

157

158

159

160

161

162

163

164

165

166


## -*- coding: utf-8 -*-

# -*- coding: utf-8 -*-

"""Function Calling Open Source.ipynb

Automatically generated by Colaboratory.

Original file is located at

https://colab.research.google.com/drive/1CgRaeM0RxO1DFNldHMF1ZgzKXpRCnEKX


"""

import locale

locale.getpreferredencoding = lambda: "UTF-8"

!pip install -q langchain

import gc, inspect, json, re

import xml.etree.ElementTree as ET

from functools import partial

from typing import get_type_hints

import transformers

import torch

from langchain.chains.openai_functions import convert_to_openai_function

from langchain.utils.openai_functions import convert_pydantic_to_openai_function

from langchain.pydantic_v1 import BaseModel, Field, validator

model_name = "teknium/OpenHermes-2.5-Mistral-7B"

def load_model(model_name: str):

tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)

with torch.device("cuda:0"):

    model = transformers.AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16).eval()

return tokenizer, model


tokenizer, model = load_model(model_name)

def delete_model(*args):

for var in args:

    if var in globals():

        del globals()[var]

gc.collect()

torch.cuda.empty_cache()


class BookRecommendation(BaseModel):

"""Provides book recommendations based on specified interest."""

interest: str = Field(description="question of user interest about a book.")

recommended_book: str = Field(description="answer to recommend a book")

@validator("interest")

def interests_must_not_be_empty(cls, field):

    if not field:

        raise ValueError("Interest cannot be empty.")

    return field


class Joke(BaseModel):

"""Get a joke that includes the setup and punchline"""

setup: str = Field(description="question to set up a joke")

punchline: str = Field(description="answer to resolve the joke")

# You can add custom validation logic easily with Pydantic.

@validator("setup")

def question_ends_with_question_mark(cls, field):

    if field[-1] != "?":

        raise ValueError("Badly formed question!")

    return field


class SongRecommendation(BaseModel):

"""Provides song recommendations based on specified genre."""

genre: str = Field(description="question to recommend a song.")

song: str = Field(description="answer to recommend a song")

@validator("genre")

def genre_must_not_be_empty(cls, field):

    if not field:

        raise ValueError("genre cannot be empty.")

    return field


convert_pydantic_to_openai_function(SongRecommendation)

def extract_function_calls(completion):

completion = completion.strip()

pattern = r"(<multiplefunctions>(.*?)</multiplefunctions>)"

match = re.search(pattern, completion, re.DOTALL)

if not match:

    return None

multiplefn = match.group(1)

root = ET.fromstring(multiplefn)

functions = root.findall("functioncall")

return [json.loads(fn.text) for fn in functions]


def generate_hermes(prompt, model, tokenizer, generation_config_overrides={}):

fn = """{"name": "function_name", "arguments": {"arg_1": "value_1", "arg_2": value_2, ...}}"""

prompt = f"""<|im_start|>system


You are a helpful assistant with access to the following functions:

{convert_pydantic_to_openai_function(Joke)}

{convert_pydantic_to_openai_function(Bo
… (1,562 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 70. `summarize[6].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:50, ended 2026-12-28 23:40:50

Inputs:

```json
{
  "windows": [
    {
      "title": "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)",
      "headers": [
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > Expand file tree",
        "Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B > File metadata and controls",
        "-- coding: utf-8 --",
        "Root"
      ],
      "first_chunk": 933,
      "last_chunk": 944,
      "chunk_count": 12
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)

Nothing on the focus.
```

### 71. `summarize[6].one.overview` · agent · completed · 1.4 s

- Started 2026-12-28 23:40:50, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 554 tokens in, 78 out, session `flow-synthesize_documents-0a1cdd73/summarize_6`
- Speed: prefill 1,579 tokens/s (0.4 s), generation 81.5 tokens/s (1.0 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short:
The document says nothing on the focus. It does not provide information regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Root (5 sections)]

## Open questions or gaps:
The document does not address any part of the focus.
```

Result:

```text
## In short:
The document says nothing on the focus. It does not provide information regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Root (5 sections)]

## Open questions or gaps:
The document does not address any part of the focus.
```

### 72. `summarize[6].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "document": "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "overview": "## In short:\nThe document says nothing on the focus. It does not provide information regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points:\n* Nothing on the focus. [Root (5 sections)]\n\n## Open questions or gaps:\nThe document does not address any part of the focus.",
  "with_parts": false,
  "parts": "## Function-Calling-Mistral-7B/functioncallingopensource.py at main · AIAnytime/Function-Calling-Mistral-7B … Root (5 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md

## In short:
The document says nothing on the focus. It does not provide information regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Root (5 sections)]

## Open questions or gaps:
The document does not address any part of the focus.
```

### 73. `summarize[7].one` · flow · completed · 6.1 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "file": "knowledge/local-prompts/functiongemma.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/functiongemma.md

## In short:
The document describes FunctionGemma, a lightweight, text-only function calling model based on the Gemma 3 270M architecture. It notes that FunctionGemma uses a different chat format than Gemma 3 and is designed for high performance after fine-tuning on task-specific data. The text contains no information regarding rules for tool calling prompts for local models, nor does it mention Qwen or Mistral.

## Key points:
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture [functiongemma].
* FunctionGemma uses a different chat format than the Gemma 3 architecture it is built upon [functiongemma].
* The model is designed to be highly performant following further fine-tuning on single turn or multiturn task specific data [functiongemma].

## Open questions or gaps:
The document does not provide information on rules for tool calling prompts for local models, nor does it address how Qwen and Mistral differ.
```

### 74. `summarize[7].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/functiongemma.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:51 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/functiongemma.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/functiongemma.md", "total_chunks": 7, "sections": [ { "header": "functiongemma", "first_chunk": 807, "last_chunk": 813, "chunk_count": 7 } ], "windows": [ { "title": "functiongemma", "headers": [ "functiongemma" ], "first_chunk": 807, "last_chunk": 813, "chunk_count": 7 } ] } </external_data> |

Result:

```json
{
  "file_path": "local-prompts/functiongemma.md",
  "total_chunks": 7,
  "sections": [
    {
      "header": "functiongemma",
      "first_chunk": 807,
      "last_chunk": 813,
      "chunk_count": 7
    }
  ],
  "windows": [
    {
      "title": "functiongemma",
      "headers": [
        "functiongemma"
      ],
      "first_chunk": 807,
      "last_chunk": 813,
      "chunk_count": 7
    }
  ]
}
```

### 75. `summarize[7].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "windows": [
    {
      "title": "functiongemma",
      "headers": [
        "functiongemma"
      ],
      "first_chunk": 807,
      "last_chunk": 813,
      "chunk_count": 7
    }
  ]
}
```

Result:

```json
[
  {
    "title": "functiongemma",
    "headers": [
      "functiongemma"
    ],
    "first_chunk": 807,
    "last_chunk": 813,
    "chunk_count": 7
  }
]
```

### 76. `summarize[7].one.parts` · loop · completed · 2.9 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:54

### 77. `summarize[7].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:51

Inputs:

```json
{
  "first_chunk": 807,
  "last_chunk": 813
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:51 | `knowledge_fetch_chunks` | {"first_chunk": 807, "last_chunk": 813} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/functiongemma.md: chunks 807-813 (7) === ## functiongemma # functiongemma Source: https://ollama.com/library/functiongemma, retrieved 2026-12-27 264.6K Downloads Updated 1 year ago ollama run functiongemma Requires Ollama v0.13.5 or later FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. Th… |

Result:

```text
=== local-prompts/functiongemma.md: chunks 807-813 (7) ===


## functiongemma

# functiongemma

Source: https://ollama.com/library/functiongemma, retrieved 2026-12-27

264.6K Downloads Updated 1 year ago

ollama run functiongemma

Requires Ollama v0.13.5 or later

FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.

FunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.

Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.

Furthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.

Run the python example with `uv run tool.py`

# /// script
# requires-python = ">=3.11"
# dependencies = [
# "ollama",
# "rich",
# ]
# ///
"""
Single tool, single turn example.
Run with: uv run tool.py
"""
import json
from rich import print
from ollama import chat
model = 'functiongemma'
def get_weather(city: str) -> str:
  """
  Get the current weather for a city.
  Args:
    city: The name of the city
  Returns:
    A string describing the weather
  """
  return json.dumps({'city': city, 'temperature': 22, 'unit': 'celsius', 'condition': 'sunny'})
messages = [{'role': 'user', 'content': 'What is the weather in Paris?'}]
print('Prompt:', messages[0]['content'])
response = chat(model, messages=messages, tools=[get_weather])
if response.message.tool_calls:
  tool = response.message.tool_calls[0]
  print(f'Calling: {tool.function.name}({tool.function.arguments})')
  result = get_weather(**tool.function.arguments)
  print(f'Result: {result}')
  messages.append(response.message)
  messages.append({'role': 'tool', 'content': result})
  final = chat(model, messages=messages)
  print('Response:', final.message.content)
else:
  print('Response:', response.message.content)


Run the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`

/**
 * Single tool, single turn example.
 * Run with: bun run tool.ts or npx tsx tool.ts
 */
const OLLAMA_HOST = process.env.OLLAMA_HOST || 'http://localhost:11434';
const MODEL = 'functiongemma';
function getWeather(city: string): string {
  return JSON.stringify({ city, temperature: 22, unit: 'celsius', condition: 'sunny' });
}
c
… (2,491 more characters)
```

### 78. `summarize[7].one.parts[0].summary` · agent · completed · 2.9 s

- Started 2026-12-28 23:40:51, ended 2026-12-28 23:40:54

Inputs:

```json
{
  "document": "knowledge/local-prompts/functiongemma.md",
  "section": "functiongemma",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/functiongemma.md: chunks 807-813 (7) ===\n\n\n## functiongemma\n\n# functiongemma\n\nSource: https://ollama.com/library/functiongemma, retrieved 2026-12-27\n\n264.6K Downloads Updated 1 year ago\n\nollama run functiongemma\n\nRequires Ollama v0.13.5 or later\n\nFunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.\n\nFunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.\n\nBuilt on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.\n\nFurthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.\n\nRun the python example with `uv run tool.py`\n\n# /// script\n# requires-python = \">=3.11\"\n# dependencies = [\n# \"ollama\",\n# \"rich\",\n# ]\n# ///\n\"\"\"\nSingle tool, single turn example.\nRun with: uv run tool.py\n\"\"\"\nimport json\nfrom rich import print\nfrom ollama import chat\nmodel = 'functiongemma'\ndef get_weather(city: str) -> str:\n  \"\"\"\n  Get the current weather for a city.\n  Args:\n    city: The name of the city\n  Returns:\n    A string describing the weather\n  \"\"\"\n  return json.dumps({'city': city, 'temperature': 22, 'unit': 'celsius', 'condition': 'sunny'})\nmessages = [{'role': 'user', 'content': 'What is the weather in Paris?'}]\nprint('Prompt:', messages[0]['content'])\nresponse = chat(model, messages=messages, tools=[get_weather])\nif response.message.tool_calls:\n  tool = response.message.tool_calls[0]\n  print(f'Calling: {tool.function.name}({tool.function.arguments})')\n  result = get_weather(**tool.function.arguments)\n  print(f'Result: {result}')\n  messages.append(response.message)\n  messages.append({'role': 'tool', 'content': result})\n  final = chat(model, messages=messages)\n  print('Response:', final.message.content)\nelse:\n  print('Response:', response.message.content)\n\n\nRun the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`\n\n/**\n * Single tool, single t
… (2,878 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,015 tokens in, 106 out, session `flow-synthesize_documents-0a1cdd73/summarize_7/parts_0`
- Speed: prefill 1,389 tokens/s (1.5 s), generation 76.6 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/functiongemma.md** (functiongemma), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/functiongemma.md: chunks 807-813 (7) ===


## functiongemma

# functiongemma

Source: https://ollama.com/library/functiongemma, retrieved 2026-12-27

264.6K Downloads Updated 1 year ago

ollama run functiongemma

Requires Ollama v0.13.5 or later

FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.

FunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.

Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.

Furthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.

Run the python example with `uv run tool.py`

# /// script
# requires-python = ">=3.11"
# dependencies = [
# "ollama",
# "rich",
# ]
# ///
"""
Single tool, single turn example.
Run with: uv run tool.py
"""
import json
from rich import print
from ollama import chat
model = 'functiongemma'
def get_weather(city: str) -> str:
  """
  Get the current weather for a city.
  Args:
    city: The name of the city
  Returns:
    A string describing the weather
  """
  return json.dumps({'city': city, 'temperature': 22, 'unit': 'celsius', 'condition': 'sunny'})
messages = [{'role': 'user', 'content': 'What is the weather in Paris?'}]
print('Prompt:', messages[0]['content'])
response = chat(model, messages=messages, tools=[get_weather])
if response.message.tool_calls:
  tool = response.message.tool_calls[0]
  print(f'Calling: {tool.function.name}({tool.function.arguments})')
  result = get_weather(**tool.function.arguments)
  print(f'Result: {result}')
  messages.append(response.message)
  messages.append({'role': 'tool', 'content': result})
  final = chat(model, messages=messages)
  print('Response:', final.message.content)
else:
  print('Response:', response.message.content)


Run the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`

/**
 * Single tool, single turn example.
 * Run with: bun run tool.ts or npx tsx tool.ts
 */
const OLLAMA_HOST = process.env.OLLAMA_HOST || 'http://localhost:11434';
const MODEL = 'functiongemma';
function getWeather(city: string): string {
  return JSON.stringify({ city, temperature: 22, unit: 'celsius', condition: 'sunny' });
}
const tools = [
  {
    type: 'function',
    function: {
      name: 'get_weather',
      description: 'Get the current weather for a city.',
      parameters: {
        type: 'object',
        properties: {
          city: { type: 'string', description: 'The name of the city' },
        },
        required: ['city'],
      },
    },
  },
];
interface Message {
  role: string;
  content: string;
  tool_calls?: { function: { name: string; arguments: Record<string, string> } }[];
}
interface ChatResponse {
  message: Message;
}
async function chat(messages: Message[]): Promise<ChatResponse> {
  const response = await fetch(`${OLLAMA_HOST}/api/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ model: MODEL, messages, tools, stream: false }),
  });
  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status} ${await response.text()}`);
  }
  return response.json();
}
async function main() {

  const messages: Message[] = [{ role: 'user', content: 'What is the weather in Paris?' }];
  console.log('Prompt:', messages[0].content);
  const response = await chat(messages);
  if (response.message.tool_calls?.length) {
    const tool = response.message.tool_calls[0];
    console.log(`Calling: ${tool.function.name}(${JSON.stringify(tool.function.arguments)})\n`);
    const result = getWeather(tool.function.arguments.city);
    console.log('Function Result:', result);
    messages.push(response.message);
    messages.push({ role: 'tool', content: result });
    const final = await chat(messages);
    console.log('Response:', final.message.content);
  } else {
    console.log('Response:', response.message.content);
  }
}
main().catch(console.error);

| Benchmark | n-shot | Function Gemma 270m | 
|---|---|---|
| BFCL Simple | 0-shot | 61.6 | 
| BFCL Multiple | 0-shot | 63.5 | 
| BFCL Parallel | 0-shot | 39 | 
| BFCL Parallel Multiple | 0-shot | 29.5 | 
| BFCL Live Simple | 0-shot | 36.2 | 
| BFCL Live Multiple | 0-shot | 25.7 | 
| BFCL Live Parallel | 0-shot | 22.9 | 
| BFCL Live Parallel Multiple | 0-shot | 20.8 | 
| BFCL Relevance | 0-shot | 61.1 | 
| BFCL Irrelevance | 0-shot | 73.7 |

Th
… (324 more characters)
```

Answer:

```text
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.
* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.
* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.
* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral.
```

Result:

```text
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.
* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.
* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.
* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral.
```

### 79. `summarize[7].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:40:54, ended 2026-12-28 23:40:54

Inputs:

```json
{
  "windows": [
    {
      "title": "functiongemma",
      "headers": [
        "functiongemma"
      ],
      "first_chunk": 807,
      "last_chunk": 813,
      "chunk_count": 7
    }
  ],
  "summaries": [
    "* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.\n* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.\n* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.\n* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral."
  ]
}
```

Result:

```text
## functiongemma

* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.
* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.
* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.
* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral.
```

### 80. `summarize[7].one.overview` · agent · completed · 3.0 s

- Started 2026-12-28 23:40:54, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "document": "knowledge/local-prompts/functiongemma.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## functiongemma\n\n* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.\n* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.\n* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.\n* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 588 tokens in, 219 out, session `flow-synthesize_documents-0a1cdd73/summarize_7`
- Speed: prefill 1,537 tokens/s (0.4 s), generation 85.6 tokens/s (2.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/functiongemma.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## functiongemma

* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.
* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.
* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.
* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral.
</external_data>
```

Answer:

```text
## In short:
The document describes FunctionGemma, a lightweight, text-only function calling model based on the Gemma 3 270M architecture. It notes that FunctionGemma uses a different chat format than Gemma 3 and is designed for high performance after fine-tuning on task-specific data. The text contains no information regarding rules for tool calling prompts for local models, nor does it mention Qwen or Mistral.

## Key points:
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture [functiongemma].
* FunctionGemma uses a different chat format than the Gemma 3 architecture it is built upon [functiongemma].
* The model is designed to be highly performant following further fine-tuning on single turn or multiturn task specific data [functiongemma].

## Open questions or gaps:
The document does not provide information on rules for tool calling prompts for local models, nor does it address how Qwen and Mistral differ.
```

Result:

```text
## In short:
The document describes FunctionGemma, a lightweight, text-only function calling model based on the Gemma 3 270M architecture. It notes that FunctionGemma uses a different chat format than Gemma 3 and is designed for high performance after fine-tuning on task-specific data. The text contains no information regarding rules for tool calling prompts for local models, nor does it mention Qwen or Mistral.

## Key points:
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture [functiongemma].
* FunctionGemma uses a different chat format than the Gemma 3 architecture it is built upon [functiongemma].
* The model is designed to be highly performant following further fine-tuning on single turn or multiturn task specific data [functiongemma].

## Open questions or gaps:
The document does not provide information on rules for tool calling prompts for local models, nor does it address how Qwen and Mistral differ.
```

### 81. `summarize[7].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "document": "knowledge/local-prompts/functiongemma.md",
  "overview": "## In short:\nThe document describes FunctionGemma, a lightweight, text-only function calling model based on the Gemma 3 270M architecture. It notes that FunctionGemma uses a different chat format than Gemma 3 and is designed for high performance after fine-tuning on task-specific data. The text contains no information regarding rules for tool calling prompts for local models, nor does it mention Qwen or Mistral.\n\n## Key points:\n* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture [functiongemma].\n* FunctionGemma uses a different chat format than the Gemma 3 architecture it is built upon [functiongemma].\n* The model is designed to be highly performant following further fine-tuning on single turn or multiturn task specific data [functiongemma].\n\n## Open questions or gaps:\nThe document does not provide information on rules for tool calling prompts for local models, nor does it address how Qwen and Mistral differ.",
  "with_parts": false,
  "parts": "## functiongemma\n\n* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture.\n* While it shares the same architecture as Gemma 3, FunctionGemma uses a different chat format.\n* The model is designed to be highly performant after further fine-tuning on single turn or multiturn task specific data.\n* The provided text contains no information regarding rules for tool calling prompts for local models in general, nor does it mention Qwen or Mistral."
}
```

Result:

```text
# knowledge/local-prompts/functiongemma.md

## In short:
The document describes FunctionGemma, a lightweight, text-only function calling model based on the Gemma 3 270M architecture. It notes that FunctionGemma uses a different chat format than Gemma 3 and is designed for high performance after fine-tuning on task-specific data. The text contains no information regarding rules for tool calling prompts for local models, nor does it mention Qwen or Mistral.

## Key points:
* FunctionGemma is a lightweight, text-only function calling model built on the Gemma 3 270M architecture [functiongemma].
* FunctionGemma uses a different chat format than the Gemma 3 architecture it is built upon [functiongemma].
* The model is designed to be highly performant following further fine-tuning on single turn or multiturn task specific data [functiongemma].

## Open questions or gaps:
The document does not provide information on rules for tool calling prompts for local models, nor does it address how Qwen and Mistral differ.
```

### 82. `summarize[8].one` · flow · completed · 6.8 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "file": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md

## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!].
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions].

## Open questions or gaps
The document does not address any part of the focus.
```

### 83. `summarize[8].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:57 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md", "ma… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md", "total_chunks": 21, "sections": [ { "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita", "first_chunk": 759, "last_chunk": 759, "chunk_count": 1 }, { "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights", "first_chunk": 760, "last_chunk": 760, "chunk_count": 1 }, { "… |

Result:

```json
{
  "file_path": "local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "total_chunks": 21,
  "sections": [
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
      "first_chunk": 759,
      "last_chunk": 759,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights",
      "first_chunk": 760,
      "last_chunk": 760,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date",
      "first_chunk": 761,
      "last_chunk": 761,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size",
      "first_chunk": 762,
      "last_chunk": 762,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source",
      "first_chunk": 763,
      "last_chunk": 763,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support",
      "first_chunk": 764,
      "last_chunk": 764,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data",
      "first_chunk": 765,
      "last_chunk": 765,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths",
      "first_chunk": 766,
      "last_chunk": 766,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability",
      "first_chunk": 767,
      "last_chunk": 767,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window",
      "first_chunk": 768,
      "last_chunk": 768,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test",
      "first_chunk": 769,
      "last_chunk": 769,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Benchmark",
      "first_chunk": 770,
      "last_chunk": 770,
      "chunk_count": 1
    },
    {
      "header": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 1",
      "first_chunk": 771,
      "last_chunk": 771,
      "chunk_count": 1
    },
 
… (4,961 more characters)
```

### 84. `summarize[8].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "windows": [
    {
      "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)",
      "headers": [
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Benchmark",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 1",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 2",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 3",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!"
      ],
      "first_chunk": 759,
      "last_chunk": 774,
      "chunk_count": 16
    },
    {
      "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions",
      "header
… (524 more characters)
```

Result:

```json
[
  {
    "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)",
    "headers": [
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Benchmark",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 1",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 2",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 3",
      "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!"
    ],
    "first_chunk": 759,
    "last_chunk": 774,
    "chunk_count": 16
  },
  {
    "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions",
    "headers": [
      "Gemma 3 27B: Multimodal AI with Function Calling via Lan
… (437 more characters)
```

### 85. `summarize[8].one.parts` · loop · completed · 3.3 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:41:01

### 86. `summarize[8].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:57, ended 2026-12-28 23:40:57

Inputs:

```json
{
  "first_chunk": 759,
  "last_chunk": 774
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:57 | `knowledge_fetch_chunks` | {"first_chunk": 759, "last_chunk": 774} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 759-774 (16) === ## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita # Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita Source: https://blogs.novita.ai/gemma-3-27b-function-calling/, retrieved 2026-12-27 ## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights #### Key H… |

Result:

```text
=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 759-774 (16) ===


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita

# Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita

Source: https://blogs.novita.ai/gemma-3-27b-function-calling/, retrieved 2026-12-27


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights

#### Key Highlights

**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.

**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.

Combined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.

**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date

### Release Date

March 12, 2025


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size

### Model Size

27 billion parameters


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source

### Open Source

Yes (released by Google)


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support

### Language Support

Over 140 languages


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data

### Training Data

14 trillion tokens


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths

### Strengths

Math, coding, instruction following


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability

### Multimodal Capability

Yes (processes images and text, outputs text)


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window

### Context Window

128K tokens


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test

### Gemma 3 27B Multimodal Capability Test

**Prompt:** Tell me how many times the elo score increased from gemma 2 27b to gemma 3 27b?

From Google

**Output:** Accurately
… (2,866 more characters)
```

### 87. `summarize[8].one.parts[0].summary` · agent · completed · 1.7 s

- Started 2026-12-28 23:40:58, ended 2026-12-28 23:40:59

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "section": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 759-774 (16) ===\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita\n\n# Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita\n\nSource: https://blogs.novita.ai/gemma-3-27b-function-calling/, retrieved 2026-12-27\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights\n\n#### Key Highlights\n\n**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.\n\n**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.\n\nCombined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.\n\n**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date\n\n### Release Date\n\nMarch 12, 2025\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size\n\n### Model Size\n\n27 billion parameters\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source\n\n### Open Source\n\nYes (released by Google)\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support\n\n### Language Support\n\nOver 140 languages\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data\n\n### Training Data\n\n14 trillion tokens\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths\n\n### Strengths\n\nMath, coding, instruction following\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > 
… (3,538 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,117 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_8/parts_0`
- Speed: prefill 1,332 tokens/s (1.6 s), generation 77.1 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md** (Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 759-774 (16) ===


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita

# Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita

Source: https://blogs.novita.ai/gemma-3-27b-function-calling/, retrieved 2026-12-27


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights

#### Key Highlights

**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.

**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.

Combined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.

**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date

### Release Date

March 12, 2025


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size

### Model Size

27 billion parameters


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source

### Open Source

Yes (released by Google)


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support

### Language Support

Over 140 languages


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data

### Training Data

14 trillion tokens


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths

### Strengths

Math, coding, instruction following


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability

### Multimodal Capability

Yes (processes images and text, outputs text)


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window

### Context Window

128K tokens


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test

### Gemma 3 27B Multimodal Capability Test

**Prompt:** Tell me how many times the elo score increased from gemma 2 27b to gemma 3 27b?

From Google

**Output:** Accurately identified the numbers but did not calculate the multiples as instructed by the prompt; instead, only calculated the difference.

Based on the image, here’s the calculation:

Gemma 2 27B Elo score:1220
Gemma 3 27B Elo score:1338

Increase:1338 - 1220 = 118The Elo score increased by

118points from Gemma 2 27B to Gemma 3 27B.


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Benchmark

### Gemma 3 27B Benchmark

| Benchmark | Gemma 3 27B | DeepSeek R1 | LLaMA 3.3 70B | 
|---|---|---|---|
| LMSys Elo Score | 1339 | ~1360 | ~1260 | 
| MMLU-Pro | 67.5 | 84.0 | 66.4 | 
| LiveCodeBench | 29.7 | 65.9 | ~29 | 
| GPQA Diamond | 42.4 | 71.5 | 50.5 | 
| MATH | 69.0 | 97.3 | 77.0 |

From Hugging Face


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 1

### Problem 1

Handling large files with limited resources

Although LLMs can directly process images or videos, handling large files (e.g., long videos or high-resolution images) can consume significant resources and may exceed the model’s context window.

**Function Calling Role:** Distribute complex or resource-heavy tasks to external systems, allowing the LLM to focus on coordinating and integrating results.


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 2

### Problem 2

Expanding capabilities for specific functionalities

LLMs are primarily focused on understanding and generating content, but in certain scenarios, users may need more specific functionalities (e.g., chart generation, image editing, video trimming) that go beyond the LLM’s built-in capabilities.

**Function Calling Role:** Expand the LLM’s ca
… (998 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 88. `summarize[8].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:40:59, ended 2026-12-28 23:40:59

Inputs:

```json
{
  "first_chunk": 775,
  "last_chunk": 779
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:40:59 | `knowledge_fetch_chunks` | {"first_chunk": 775, "last_chunk": 779} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 775-779 (5) === ## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling ### Step2: Use Langchain to Implement the Function Calling We’ll create a simple math application that can perform addition and multiplication ope… |

Result:

```text
=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 775-779 (5) ===


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling

### Step2: Use Langchain to Implement the Function Calling

We’ll create a simple math application that can perform addition and multiplication operations.

💡 While this guide uses LangChain for convenience, implementing function calling doesn’t require any specific framework. The key is in designing the right prompts to make the model understand and correctly invoke functions. LangChain is used here simply to streamline the implementation.

**Prerequisites**

First, install the required packages:

`pip install langchain-openai python-dotenv`**Setting Up the** **Environment**

Create a `.env` file in your project root and add your Novita AI API key:

`NOVITA_API_KEY=your_api_key_here`**Step 3: Implementation Steps**

**1. Define the Tools**

First, let’s create two simple mathematical tools using LangChain’s `@tool` decorator:

from langchain_core.tools import tool
@tool
def multiply(x: float, y: float) -> float:
    """Multiply two numbers together."""
    return x * y
@tool
def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y
tools = [multiply, add]


**2. Create the Tool Execution Function**

Next, implement a function to execute the tools:

from typing import Any, Dict, Optional, TypedDict
from langchain_core.runnables import RunnableConfig
class ToolCallRequest(TypedDict):
    name: str
    arguments: Dict[str, Any]
def invoke_tool(
    tool_call_request: ToolCallRequest, 
    config: Optional[RunnableConfig] = None
):
    """Execute the specified tool with given arguments."""
    tool_name_to_tool = {tool.name: tool for tool in tools}
    name = tool_call_request["name"]
    requested_tool = tool_name_to_tool[name]
    return requested_tool.invoke(tool_call_request["arguments"], config=config)


**3. Set Up the LangChain Pipeline**

Create a chain that uses Novita AI’s LLM to select and prepare tool calls:

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import render_text_description
def create_chain():
    """Create a chain that uses the specified LLM model to select and prepare tool calls."""
    model = ChatOpenAI(
        model="google/gemma-3-27b-it",
        api_key=os.getenv("NOVITA_API_KEY"),
        base_url="https://api.novita.ai/v3/openai",
    )
    
    rendered_tools = render_text_description(tools)
    system_prompt = f"""\
    You are an assistant that has access to the following set of tools. 
    Here are the names and descriptions for each tool:
    {rendered_tools}
    Given the user input, return the name and input of the tool to use. 
    Return your response as 
… (2,189 more characters)
```

### 89. `summarize[8].one.parts[1].summary` · agent · completed · 1.5 s

- Started 2026-12-28 23:40:59, ended 2026-12-28 23:41:01

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "section": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 775-779 (5) ===\n\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling\n\n### Step2: Use Langchain to Implement the Function Calling\n\nWe’ll create a simple math application that can perform addition and multiplication operations.\n\n💡 While this guide uses LangChain for convenience, implementing function calling doesn’t require any specific framework. The key is in designing the right prompts to make the model understand and correctly invoke functions. LangChain is used here simply to streamline the implementation.\n\n**Prerequisites**\n\nFirst, install the required packages:\n\n`pip install langchain-openai python-dotenv`**Setting Up the** **Environment**\n\nCreate a `.env` file in your project root and add your Novita AI API key:\n\n`NOVITA_API_KEY=your_api_key_here`**Step 3: Implementation Steps**\n\n**1. Define the Tools**\n\nFirst, let’s create two simple mathematical tools using LangChain’s `@tool` decorator:\n\nfrom langchain_core.tools import tool\n@tool\ndef multiply(x: float, y: float) -> float:\n    \"\"\"Multiply two numbers together.\"\"\"\n    return x * y\n@tool\ndef add(x: int, y: int) -> int:\n    \"\"\"Add two numbers.\"\"\"\n    return x + y\ntools = [multiply, add]\n\n\n**2. Create the Tool Execution Function**\n\nNext, implement a function to execute the tools:\n\nfrom typing import Any, Dict, Optional, TypedDict\nfrom langchain_core.runnables import RunnableConfig\nclass ToolCallRequest(TypedDict):\n    name: str\n    arguments: Dict[str, Any]\ndef invoke_tool(\n    tool_call_request: ToolCallRequest, \n    config: Optional[RunnableConfig] = None\n):\n    \"\"\"Execute the specified tool with given arguments.\"\"\"\n    tool_name_to_tool = {tool.name: tool for tool in tools}\n    name = tool_call_request[\"name\"]\n    requested_tool = tool_name_to_tool[name]\n    return requested_tool.invoke(tool_call_request[\"arguments\"], config=config)\n\n\n**3. Set Up the LangChain Pipeline**\n\nCreate a chain that uses Novita AI’s LLM to select and prepare tool calls:\n\nfrom langchain_openai import ChatOpenAI\nfrom langchain_core.output_par
… (3,053 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,907 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_8/parts_1`
- Speed: prefill 1,374 tokens/s (1.4 s), generation 77.7 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md** (Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md: chunks 775-779 (5) ===


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling

### Step2: Use Langchain to Implement the Function Calling

We’ll create a simple math application that can perform addition and multiplication operations.

💡 While this guide uses LangChain for convenience, implementing function calling doesn’t require any specific framework. The key is in designing the right prompts to make the model understand and correctly invoke functions. LangChain is used here simply to streamline the implementation.

**Prerequisites**

First, install the required packages:

`pip install langchain-openai python-dotenv`**Setting Up the** **Environment**

Create a `.env` file in your project root and add your Novita AI API key:

`NOVITA_API_KEY=your_api_key_here`**Step 3: Implementation Steps**

**1. Define the Tools**

First, let’s create two simple mathematical tools using LangChain’s `@tool` decorator:

from langchain_core.tools import tool
@tool
def multiply(x: float, y: float) -> float:
    """Multiply two numbers together."""
    return x * y
@tool
def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y
tools = [multiply, add]


**2. Create the Tool Execution Function**

Next, implement a function to execute the tools:

from typing import Any, Dict, Optional, TypedDict
from langchain_core.runnables import RunnableConfig
class ToolCallRequest(TypedDict):
    name: str
    arguments: Dict[str, Any]
def invoke_tool(
    tool_call_request: ToolCallRequest, 
    config: Optional[RunnableConfig] = None
):
    """Execute the specified tool with given arguments."""
    tool_name_to_tool = {tool.name: tool for tool in tools}
    name = tool_call_request["name"]
    requested_tool = tool_name_to_tool[name]
    return requested_tool.invoke(tool_call_request["arguments"], config=config)


**3. Set Up the LangChain Pipeline**

Create a chain that uses Novita AI’s LLM to select and prepare tool calls:

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import render_text_description
def create_chain():
    """Create a chain that uses the specified LLM model to select and prepare tool calls."""
    model = ChatOpenAI(
        model="google/gemma-3-27b-it",
        api_key=os.getenv("NOVITA_API_KEY"),
        base_url="https://api.novita.ai/v3/openai",
    )
    
    rendered_tools = render_text_description(tools)
    system_prompt = f"""\
    You are an assistant that has access to the following set of tools. 
    Here are the names and descriptions for each tool:
    {rendered_tools}
    Given the user input, return the name and input of the tool to use. 
    Return your response as a JSON blob with 'name' and 'arguments' keys.
    The `arguments` should be a dictionary, with keys corresponding 
    to the argument names and the values corresponding to the requested values.
    """
    prompt = ChatPromptTemplate.from_messages(
        [("system", system_prompt), ("user", "{input}")]
    )
    return prompt | model | JsonOutputParser()


**4. Create the Main Processing Function**

Implement the main function that processes mathematical queries:

def process_math_query(query: str):
    """Process a mathematical query by using an LLM to select the appropriate tool and execute it."""
    chain = create_chain()
    message = chain.invoke({"input": query})
    result = invoke_tool(message, config=None)
    return message, result


**5. Usage Example**

Here’s how to use the implementation:

if __name__ == "__main__":
    message, result = process_math_query(
        "meta-llama/llama-3.3-70b-instruct", 
        "what's 3 plus 1132"
    )
    print(result)  # Output: 1135


Gemma 3 27B redefines multimodal AI with industry-leading performance in math, coding, and instruction-based tasks. Its **multimodal integration** and extensive **training data** make it a versatile tool for developers and researchers.


## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions

#### Frequently Asked Questions

**What is Gemma 3 27B?**

Gemma 3 27B is a multimodal AI model with **27 billion parameters**, capable of processing **text and images** and supporting over **140 languages**.

**How does Gemma 3 27B compare to its predecessor?**

Gemma 3 
… (471 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 90. `summarize[8].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:01, ended 2026-12-28 23:41:01

Inputs:

```json
{
  "windows": [
    {
      "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)",
      "headers": [
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > Key Highlights",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Release Date",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Model Size",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Open Source",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Language Support",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Training Data",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Strengths",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Multimodal Capability",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Context Window",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Multimodal Capability Test",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What is Gemma 3 27B? > Gemma 3 27B Benchmark",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 1",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 2",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > What problems can be solved by combining Multimodal Models with Function Calling? > Problem 3",
        "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!"
      ],
      "first_chunk": 759,
      "last_chunk": 774,
      "chunk_count": 16
    },
    {
      "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions",
      "header
… (603 more characters)
```

Result:

```text
## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)

Nothing on the focus.

## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions

Nothing on the focus.
```

### 91. `summarize[8].one.overview` · agent · completed · 3.4 s

- Started 2026-12-28 23:41:01, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)\n\nNothing on the focus.\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 697 tokens in, 255 out, session `flow-synthesize_documents-0a1cdd73/summarize_8`
- Speed: prefill 1,406 tokens/s (0.5 s), generation 90.9 tokens/s (2.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)

Nothing on the focus.

## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!].
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions].

## Open questions or gaps
The document does not address any part of the focus.
```

Result:

```text
## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!].
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions].

## Open questions or gaps
The document does not address any part of the focus.
```

### 92. `summarize[8].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "overview": "## In short\nThe document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!].\n* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions].\n\n## Open questions or gaps\nThe document does not address any part of the focus.",
  "with_parts": false,
  "parts": "## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it! (16 sections)\n\nNothing on the focus.\n\n## Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md

## In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita … Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step1: Get API Key and Install it!].
* Nothing on the focus [Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling & Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita > How to Use Llama 3.3 70B Function Calling via Novita AI > Step2: Use Langchain to Implement the Function Calling > Frequently Asked Questions].

## Open questions or gaps
The document does not address any part of the focus.
```

### 93. `summarize[9].one` · flow · completed · 6.4 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "file": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md

## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document does not address any part of the focus.

## Key points
* Nothing on the focus. [Step 5: Crafting the System Message]
* Nothing on the focus. [Step 6: Building the Gradio UI]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models, nor does it provide information on how Qwen, Gemma, and Mistral differ.
```

### 94. `summarize[9].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:04 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Gemma 3- Multi-Function Calling Simplified.md", "total_chunks": 27, "sections": [ { "header": "Gemma 3: Multi-Function Calling Simplified", "first_chunk": 780, "last_chunk": 780, "chunk_count": 1 }, { "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama", "first_chunk": 781, "last_chunk": 781, "chunk_count": 1 }, { "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Int… |

Result:

```json
{
  "file_path": "local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "total_chunks": 27,
  "sections": [
    {
      "header": "Gemma 3: Multi-Function Calling Simplified",
      "first_chunk": 780,
      "last_chunk": 780,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
      "first_chunk": 781,
      "last_chunk": 781,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction",
      "first_chunk": 782,
      "last_chunk": 782,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?",
      "first_chunk": 783,
      "last_chunk": 783,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?",
      "first_chunk": 784,
      "last_chunk": 784,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview",
      "first_chunk": 785,
      "last_chunk": 785,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview > Functions Used:",
      "first_chunk": 786,
      "last_chunk": 786,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)",
      "first_chunk": 787,
      "last_chunk": 787,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 2: Install Required Python Packages",
      "first_chunk": 788,
      "last_chunk": 788,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 3: Setup Environment Variables",
      "first_chunk": 789,
      "last_chunk": 789,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 4: Define the Functions",
      "first_chunk": 790,
      "last_chunk": 793,
      "chunk_count": 4
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message",
      "first_chunk": 794,
      "last_chunk": 797,
      "chunk_count": 4
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI",
      "first_chunk": 798,
      "last_chunk": 798,
      "chunk_count": 1
    },
    {
      "header": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application",
      "first_chunk": 799,
      "last_chunk": 800,
      "chunk_count": 2
    },
    {
      "header": "🚀 Dynamic Multi-Function Cal
… (3,652 more characters)
```

### 95. `summarize[9].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "windows": [
    {
      "title": "Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)",
      "headers": [
        "Gemma 3: Multi-Function Calling Simplified",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview > Functions Used:",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 2: Install Required Python Packages",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 3: Setup Environment Variables",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 4: Define the Functions",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message"
      ],
      "first_chunk": 780,
      "last_chunk": 797,
      "chunk_count": 18
    },
    {
      "title": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)",
      "headers": [
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 💬 Why Dynamic Function Calling Matters",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📦 GitHub Repository",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🔑 Conclusion",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🚀 Let's Connect!",
        "✨ End > Comments"
      ],
      "first_chunk": 798,
      "last_chunk": 806,
      "chunk_count": 9
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)",
    "headers": [
      "Gemma 3: Multi-Function Calling Simplified",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview > Functions Used:",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 2: Install Required Python Packages",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 3: Setup Environment Variables",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 4: Define the Functions",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message"
    ],
    "first_chunk": 780,
    "last_chunk": 797,
    "chunk_count": 18
  },
  {
    "title": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)",
    "headers": [
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 💬 Why Dynamic Function Calling Matters",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📦 GitHub Repository",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🔑 Conclusion",
      "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🚀 Let's Connect!",
      "✨ End > Comments"
    ],
    "first_chunk": 798,
    "last_chunk": 806,
    "chunk_count": 9
  }
]
```

### 96. `summarize[9].one.parts` · loop · completed · 4.3 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:09

### 97. `summarize[9].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:04

Inputs:

```json
{
  "first_chunk": 780,
  "last_chunk": 797
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:04 | `knowledge_fetch_chunks` | {"first_chunk": 780, "last_chunk": 797} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 780-797 (18) === ## Gemma 3: Multi-Function Calling Simplified # Gemma 3: Multi-Function Calling Simplified Source: https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama, retrieved 2026-12-27 ## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama # 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama 🔍 Learn How … |

Result:

```text
=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 780-797 (18) ===


## Gemma 3: Multi-Function Calling Simplified

# Gemma 3: Multi-Function Calling Simplified

Source: https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama, retrieved 2026-12-27


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction

## 📘 Introduction

**Function Calling** allows AI models to not just answer questions, but **interact with external tools** — APIs, databases, or scripts — enabling **real-world actions from natural language**.

In this guide, we’ll build a **dynamic multi-function calling system** using **Gemma 3** running **locally** with **Ollama**.

You’ll learn how to:

🔍 Perform real-time search using Serper.dev

🌐 Translate text to different languages dynamically using MyMemory API.

⛅ Fetch weather information live using OpenWeatherMap

🧠 Answer intelligently using internal memory if the information is known

🔄 Trigger dynamic function calling using structured JSON outputs

🖥️ Build a local, privacy-preserving multi-tool AI assistant

Everything happens **locally**, ensuring **data privacy** and **offline capabilities**.


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?

## 🌐 What is Function Calling?

When using models like **Gemma3**, **function calling** is a method where the model **generates structured output** (like a JSON or function call format) **instead of plain text** — instructing your application to trigger external APIs.

According to Gemma's official documentation:

- The model - **cannot execute**the API calls itself.
- Instead, it - **outputs**structured- **function call formats**that the- **application**must parse and execute safely.

This bridges the gap between **text generation** and **real-world actions** like:

- Searching for information 
- Fetching weather updates 
- Translating text 
- Triggering agent workflows


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?

## 🛡️ Why Use Gemma 3 Locally with Ollama?

✅ **Privacy First** — Your prompts and API results stay local.

✅ **No Cloud Costs** — Avoid paid API tokens for inference.

✅ **Faster Responses** — No external latency bottlenecks.

✅ **Customizable** — Easily add more dynamic functions in future.

We are demonstrating **Gemma 3's ability to trigger dynamic multi-function calls** — not just a single tool, but **multiple based on intent**.

**Note:**

While Google's official documentation recommends using **Gemma 3 27B** for best performance and **12B** for a good balance between performance and latency
… (9,575 more characters)
```

### 98. `summarize[9].one.parts[0].summary` · agent · completed · 2.9 s

- Started 2026-12-28 23:41:04, ended 2026-12-28 23:41:07

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "section": "Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 780-797 (18) ===\n\n\n## Gemma 3: Multi-Function Calling Simplified\n\n# Gemma 3: Multi-Function Calling Simplified\n\nSource: https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama, retrieved 2026-12-27\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama\n\n# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama\n\n🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction\n\n## 📘 Introduction\n\n**Function Calling** allows AI models to not just answer questions, but **interact with external tools** — APIs, databases, or scripts — enabling **real-world actions from natural language**.\n\nIn this guide, we’ll build a **dynamic multi-function calling system** using **Gemma 3** running **locally** with **Ollama**.\n\nYou’ll learn how to:\n\n🔍 Perform real-time search using Serper.dev\n\n🌐 Translate text to different languages dynamically using MyMemory API.\n\n⛅ Fetch weather information live using OpenWeatherMap\n\n🧠 Answer intelligently using internal memory if the information is known\n\n🔄 Trigger dynamic function calling using structured JSON outputs\n\n🖥️ Build a local, privacy-preserving multi-tool AI assistant\n\nEverything happens **locally**, ensuring **data privacy** and **offline capabilities**.\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?\n\n## 🌐 What is Function Calling?\n\nWhen using models like **Gemma3**, **function calling** is a method where the model **generates structured output** (like a JSON or function call format) **instead of plain text** — instructing your application to trigger external APIs.\n\nAccording to Gemma's official documentation:\n\n- The model - **cannot execute**the API calls itself.\n- Instead, it - **outputs**structured- **function call formats**that the- **application**must parse and execute safely.\n\nThis bridges the gap between **text generation** and **real-world actions** like:\n\n- Searching for information \n- Fetching weather updates \n- Translating text \n- Triggering agent workflows\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?\n\n## 🛡️ Why Use Gemma 3 Locally with Ollama?\n\n✅ **Privacy First** — Your prompts and API results stay local.\n\n✅ **No Cloud Costs** — Avoid p
… (10,601 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,747 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_9/parts_0`
- Speed: prefill 1,379 tokens/s (2.7 s), generation 76.3 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md** (Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 780-797 (18) ===


## Gemma 3: Multi-Function Calling Simplified

# Gemma 3: Multi-Function Calling Simplified

Source: https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama, retrieved 2026-12-27


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction

## 📘 Introduction

**Function Calling** allows AI models to not just answer questions, but **interact with external tools** — APIs, databases, or scripts — enabling **real-world actions from natural language**.

In this guide, we’ll build a **dynamic multi-function calling system** using **Gemma 3** running **locally** with **Ollama**.

You’ll learn how to:

🔍 Perform real-time search using Serper.dev

🌐 Translate text to different languages dynamically using MyMemory API.

⛅ Fetch weather information live using OpenWeatherMap

🧠 Answer intelligently using internal memory if the information is known

🔄 Trigger dynamic function calling using structured JSON outputs

🖥️ Build a local, privacy-preserving multi-tool AI assistant

Everything happens **locally**, ensuring **data privacy** and **offline capabilities**.


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?

## 🌐 What is Function Calling?

When using models like **Gemma3**, **function calling** is a method where the model **generates structured output** (like a JSON or function call format) **instead of plain text** — instructing your application to trigger external APIs.

According to Gemma's official documentation:

- The model - **cannot execute**the API calls itself.
- Instead, it - **outputs**structured- **function call formats**that the- **application**must parse and execute safely.

This bridges the gap between **text generation** and **real-world actions** like:

- Searching for information 
- Fetching weather updates 
- Translating text 
- Triggering agent workflows


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?

## 🛡️ Why Use Gemma 3 Locally with Ollama?

✅ **Privacy First** — Your prompts and API results stay local.

✅ **No Cloud Costs** — Avoid paid API tokens for inference.

✅ **Faster Responses** — No external latency bottlenecks.

✅ **Customizable** — Easily add more dynamic functions in future.

We are demonstrating **Gemma 3's ability to trigger dynamic multi-function calls** — not just a single tool, but **multiple based on intent**.

**Note:**

While Google's official documentation recommends using **Gemma 3 27B** for best performance and **12B** for a good balance between performance and latency, For my local use case, I chose **Gemma 3 1B** —

✅ because it is **sufficient for lightweight dynamic function calling**,

✅ and fits **better with system resource constraints** for fast local experimentation.


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview

## 🖼️ System Architecture Overview

| Component | Function | 
| Frontend | Gradio Interface | 
| LLM | Gemma 3 (1B) via Ollama | 
| Functions | Search, Translate, Weather, General Queries | 
| Backend | Python APIs and JSON Parsing |

Below is the **dynamic flow** for handling user queries in our system — showcasing how **Gemma 3** decides between internal knowledge and triggering external functions like Search, Translation, or Weather retrieval.


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview > Functions Used:

### Functions Used:

| Task | Function | API Used | 
| Search | `google_search()` | Serper.dev | 
| Translation | `translate_text()` | MyMemory API | 
| Weather Info | `get_weather()` | OpenWeatherMap |


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)

## 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)

Install Ollama:

https://ollama.com/

Pull the model:

ollama pull gemma3:1b


*(You can also try bigger models based on usecases)*


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 2: Install Required Python Packages

## 🛠️ Step 2: Install Required Python Packages

Clone the project or navigate to your project directory.

Create a virtual environment if needed:

python -m venv venv
venv\Scripts\activate


Install the required Python libraries using the `requirements.txt` file:

pip install -r requirements.txt



## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 3: Setup Environment Variables

## 🛠️ Step 3: Setup Environment Variables

Create a `.env` file:

SERPER_API_K
… (7,588 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 99. `summarize[9].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:07, ended 2026-12-28 23:41:07

Inputs:

```json
{
  "first_chunk": 798,
  "last_chunk": 806
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:07 | `knowledge_fetch_chunks` | {"first_chunk": 798, "last_chunk": 806} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 798-806 (9) === ## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI ## 🛠️ Step 6: Building the Gradio UI The chatbot UI is developed using **Gradio Blocks**: - User input textbox - Clear dynamic detection of which function was used - Response displayed nicely with source ## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 … |

Result:

```text
=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 798-806 (9) ===


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI

## 🛠️ Step 6: Building the Gradio UI

The chatbot UI is developed using **Gradio Blocks**:

- User input textbox 
- Clear dynamic detection of which function was used 
- Response displayed nicely with source


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application

## 🛠️ Step 7: Launch the Application

Once everything is set up, run the application from your terminal:

python app.py


You will see an output similar to:

(venv) PS C:\Personal\Personal projects - ML\gemma3-function-calling\function-calling-gemma3-master\dynamic_function_calling_gemma> python app.py
* Running on local URL:  http://127.0.0.1:7860
* Running on public URL: https://28ffea36aa2a7e83b1.gradio.live


- Open the - **local URL**or- **public URL**shown in the terminal to access the Gradio Chatbot UI.
- You can now interact with the assistant — asking questions that trigger - **real-time search**,- **translation**,- **weather**, or- **memory-based answers**dynamically!

📸

Below: Screenshot from VS Code terminal showing the app launch.📸

Below: Screenshot of the Gradio Chat UI which will be launched in Browser.

Sample User Queries

| User Query | Behavior | 
| "Translate Good Morning to French" | Triggers Translation | 
| "Weather in Chennai today?" | Triggers Weather Function | 
| "Write java program for adding two numbers" | Answer from Memory | 
| "Next AWS Reinvent event?" | Dynamic Search |


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo

## 🛠️ Step 8: Demo

Below are some sample queries and how Gemma 3 dynamically triggers function calls:

🎯 **Query 1**: *Write Java Program for adding two numbers*

→ Response generated directly from **Gemma 3's internal knowledge** without calling any external API.

🌐 **Query 2**: *When is the next Cricket World Cup?*

→ **Google Search function** triggered via **Serper.dev** **API** to fetch **real-time information**.

📚 **Query 3**: *Who won the last World Cup in football?*

→ Answered directly from **Gemma 3’s internal memory** (pre-2023 knowledge).

⛅ **Query 4**: *Current weather in Chennai*

→ **Weather function** triggered to fetch **live weather data** from **OpenWeatherMap API**.

🌍 **Query 5**: *Translate "Hello" to French*

→ **Translation function** triggered dynamically for **multilingual capability**. Uses **mymemory API**.

Here’s a quick preview of the full demo (GIF) in action:

*If the GIF is not clear, you can download the full demo video from the* *GitHub repository**.*


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 💬 Why Dynamic Function Calling Matters

## 💬 Why Dynamic Function Calling Matters

✅ **Smarter Agents with Decision Making** — Instead of always answering directly, Gemma 3 dynamically decides when to 
… (1,677 more characters)
```

### 100. `summarize[9].one.parts[1].summary` · agent · completed · 1.4 s

- Started 2026-12-28 23:41:07, ended 2026-12-28 23:41:09

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "section": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 798-806 (9) ===\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI\n\n## 🛠️ Step 6: Building the Gradio UI\n\nThe chatbot UI is developed using **Gradio Blocks**:\n\n- User input textbox \n- Clear dynamic detection of which function was used \n- Response displayed nicely with source\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application\n\n## 🛠️ Step 7: Launch the Application\n\nOnce everything is set up, run the application from your terminal:\n\npython app.py\n\n\nYou will see an output similar to:\n\n(venv) PS C:\\Personal\\Personal projects - ML\\gemma3-function-calling\\function-calling-gemma3-master\\dynamic_function_calling_gemma> python app.py\n* Running on local URL:  http://127.0.0.1:7860\n* Running on public URL: https://28ffea36aa2a7e83b1.gradio.live\n\n\n- Open the - **local URL**or- **public URL**shown in the terminal to access the Gradio Chatbot UI.\n- You can now interact with the assistant — asking questions that trigger - **real-time search**,- **translation**,- **weather**, or- **memory-based answers**dynamically!\n\n📸\n\nBelow: Screenshot from VS Code terminal showing the app launch.📸\n\nBelow: Screenshot of the Gradio Chat UI which will be launched in Browser.\n\nSample User Queries\n\n| User Query | Behavior | \n| \"Translate Good Morning to French\" | Triggers Translation | \n| \"Weather in Chennai today?\" | Triggers Weather Function | \n| \"Write java program for adding two numbers\" | Answer from Memory | \n| \"Next AWS Reinvent event?\" | Dynamic Search |\n\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo\n\n## 🛠️ Step 8: Demo\n\nBelow are some sample queries and how Gemma 3 dynamically triggers function calls:\n\n🎯 **Query 1**: *Write Java Program for adding two numbers*\n\n→ Response generated directly from **Gemma 3's internal knowledge** without calling any external API.\n\n🌐 **Query 2**: *When is the next Cricket World Cup?*\n\n→ **Google Search function** triggered via **Serper.dev** **API** to fetch **real-time information**.\n\n📚 **Query 3**: *Who won the last World Cup in football?*\n\n→ Answered directly from **Gemma 3’s internal memory** (pre-2023 knowledge).\n\n⛅ **Query 4**: *Current weather in Chennai*\n\n→ **Weather function** triggered to fetch **live weather data** from **OpenWeatherMap API**.\n\n🌍 **Query 5**: *Translate \"Hello\" to French*\n\n→ **Translation function** triggered dynamically for **multilingual capability*
… (2,197 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,640 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_9/parts_1`
- Speed: prefill 1,302 tokens/s (1.3 s), generation 78.5 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md** (🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Gemma 3- Multi-Function Calling Simplified.md: chunks 798-806 (9) ===


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI

## 🛠️ Step 6: Building the Gradio UI

The chatbot UI is developed using **Gradio Blocks**:

- User input textbox 
- Clear dynamic detection of which function was used 
- Response displayed nicely with source


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application

## 🛠️ Step 7: Launch the Application

Once everything is set up, run the application from your terminal:

python app.py


You will see an output similar to:

(venv) PS C:\Personal\Personal projects - ML\gemma3-function-calling\function-calling-gemma3-master\dynamic_function_calling_gemma> python app.py
* Running on local URL:  http://127.0.0.1:7860
* Running on public URL: https://28ffea36aa2a7e83b1.gradio.live


- Open the - **local URL**or- **public URL**shown in the terminal to access the Gradio Chatbot UI.
- You can now interact with the assistant — asking questions that trigger - **real-time search**,- **translation**,- **weather**, or- **memory-based answers**dynamically!

📸

Below: Screenshot from VS Code terminal showing the app launch.📸

Below: Screenshot of the Gradio Chat UI which will be launched in Browser.

Sample User Queries

| User Query | Behavior | 
| "Translate Good Morning to French" | Triggers Translation | 
| "Weather in Chennai today?" | Triggers Weather Function | 
| "Write java program for adding two numbers" | Answer from Memory | 
| "Next AWS Reinvent event?" | Dynamic Search |


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo

## 🛠️ Step 8: Demo

Below are some sample queries and how Gemma 3 dynamically triggers function calls:

🎯 **Query 1**: *Write Java Program for adding two numbers*

→ Response generated directly from **Gemma 3's internal knowledge** without calling any external API.

🌐 **Query 2**: *When is the next Cricket World Cup?*

→ **Google Search function** triggered via **Serper.dev** **API** to fetch **real-time information**.

📚 **Query 3**: *Who won the last World Cup in football?*

→ Answered directly from **Gemma 3’s internal memory** (pre-2023 knowledge).

⛅ **Query 4**: *Current weather in Chennai*

→ **Weather function** triggered to fetch **live weather data** from **OpenWeatherMap API**.

🌍 **Query 5**: *Translate "Hello" to French*

→ **Translation function** triggered dynamically for **multilingual capability**. Uses **mymemory API**.

Here’s a quick preview of the full demo (GIF) in action:

*If the GIF is not clear, you can download the full demo video from the* *GitHub repository**.*


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 💬 Why Dynamic Function Calling Matters

## 💬 Why Dynamic Function Calling Matters

✅ **Smarter Agents with Decision Making** — Instead of always answering directly, Gemma 3 dynamically decides when to call real-world tools like search, translation, and weather APIs.

✅ **Enhanced Real-Time Knowledge** — By combining internal memory with external APIs, Gemma 3 answers both timeless and current questions without hallucination.

✅ **Safe, Structured Output** — Gemma 3 outputs strict JSON-based function calls, allowing safe parsing, controlled execution, and reduced risk of unexpected behavior.

✅ **Extendable Workflows** — With function calling, new capabilities (like database lookup, event notifications, or automation) can be added without re-training the LLM.

**Gemma 3**'s structured output enables safe, reliable, production-ready AI applications.


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📦 GitHub Repository

## 📦 GitHub Repository

🔗 GitHub - Dynamic Function Calling with Gemma 3


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🔑 Conclusion

## 🔑 Conclusion

By following this project:

✅ You built a **local, dynamic, multi-functional LLM system**

✅ You explored **Gemma 3's function calling capabilities**

✅ You connected **real-world APIs** dynamically without cloud dependency

This foundation can be extended to **file summarization**, **agent workflows**, **tool use**, and even **multi-agent systems**.

**Local + Dynamic Function calling + Smart = Future-ready AI!**


## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🚀 Let's Connect!

## 🚀 Let's Connect!

If you found this useful, feel free to connect with me:

🔗 LinkedIn - Sridhar Sampath

🔗 Hashnode Blog

🔗 GitHub Repository


## ✨ End > Comments

## Comments

Join the discussionNo comments yet. Be the first to comment.
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 101. `summarize[9].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:09, ended 2026-12-28 23:41:09

Inputs:

```json
{
  "windows": [
    {
      "title": "Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)",
      "headers": [
        "Gemma 3: Multi-Function Calling Simplified",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📘 Introduction",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🌐 What is Function Calling?",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛡️ Why Use Gemma 3 Locally with Ollama?",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🖼️ System Architecture Overview > Functions Used:",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 2: Install Required Python Packages",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 3: Setup Environment Variables",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 4: Define the Functions",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message"
      ],
      "first_chunk": 780,
      "last_chunk": 797,
      "chunk_count": 18
    },
    {
      "title": "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)",
      "headers": [
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 7: Launch the Application",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 8: Demo",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 💬 Why Dynamic Function Calling Matters",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 📦 GitHub Repository",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🔑 Conclusion",
        "🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🚀 Let's Connect!",
        "✨ End > Comments"
      ],
      "first_chunk": 798,
      "last_chunk": 806,
      "chunk_count": 9
    }
  ],
  "summaries": [
    "Nothing on the focus.",
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)

Nothing on the focus.

## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)

Nothing on the focus.
```

### 102. `summarize[9].one.overview` · agent · completed · 1.9 s

- Started 2026-12-28 23:41:09, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)\n\nNothing on the focus.\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 580 tokens in, 123 out, session `flow-synthesize_documents-0a1cdd73/summarize_9`
- Speed: prefill 1,751 tokens/s (0.3 s), generation 83.7 tokens/s (1.5 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)

Nothing on the focus.

## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document does not address any part of the focus.

## Key points
* Nothing on the focus. [Step 5: Crafting the System Message]
* Nothing on the focus. [Step 6: Building the Gradio UI]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models, nor does it provide information on how Qwen, Gemma, and Mistral differ.
```

Result:

```text
## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document does not address any part of the focus.

## Key points
* Nothing on the focus. [Step 5: Crafting the System Message]
* Nothing on the focus. [Step 6: Building the Gradio UI]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models, nor does it provide information on how Qwen, Gemma, and Mistral differ.
```

### 103. `summarize[9].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "document": "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "overview": "## In short\nThe provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document does not address any part of the focus.\n\n## Key points\n* Nothing on the focus. [Step 5: Crafting the System Message]\n* Nothing on the focus. [Step 6: Building the Gradio UI]\n\n## Open questions or gaps\nThe document does not address the rules for tool calling prompts for local models, nor does it provide information on how Qwen, Gemma, and Mistral differ.",
  "with_parts": false,
  "parts": "## Gemma 3: Multi-Function Calling Simplified … 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 5: Crafting the System Message (12 sections)\n\nNothing on the focus.\n\n## 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama > 🛠️ Step 6: Building the Gradio UI … ✨ End > Comments (8 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md

## In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document does not address any part of the focus.

## Key points
* Nothing on the focus. [Step 5: Crafting the System Message]
* Nothing on the focus. [Step 6: Building the Gradio UI]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models, nor does it provide information on how Qwen, Gemma, and Mistral differ.
```

### 104. `summarize[10].one` · flow · completed · 12.4 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "file": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md

## In short:
The document provides information regarding the tool-calling formats and implementation details for Qwen models. It states that vLLM, SGLang, and Ollama automatically handle Qwen's native `<tool_call>...</tool_call>` format without a custom parser, and notes a specific technical requirement for Qwen3.5 when using `FastModel.from_pretrained()`. The document says nothing regarding rules for local models in general or specific differences for Gemma and Mistral.

## Key points:
- vLLM, SGLang, and Ollama automatically handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) without needing a custom parser [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- Scripts may need to extract the inner text tokenizer for Qwen3.5 to avoid errors where the processor expects multimodal content blocks [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].

## Open questions or gaps:
- The document does not provide information on general rules for tool calling prompts for local models.
- The document does not address how Gemma and Mistral differ from Qwen.
```

### 105. `summarize[10].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:11 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md", "total_chunks": 29, "sections": [ { "header": "GitHub - jeaneigsi/finetunetoolcalling", "first_chunk": 945, "last_chunk": 973, "chunk_count": 29 } ], "windows": [ { "title": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)", "headers": [ "GitHub - jeaneigsi/finetunetoolcalling" ], "first_chunk": 945, "last_chunk": 962, "chunk_count": 18 }, { "title": "GitHub - jeaneigsi/fi… |

Result:

```json
{
  "file_path": "local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "total_chunks": 29,
  "sections": [
    {
      "header": "GitHub - jeaneigsi/finetunetoolcalling",
      "first_chunk": 945,
      "last_chunk": 973,
      "chunk_count": 29
    }
  ],
  "windows": [
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 945,
      "last_chunk": 962,
      "chunk_count": 18
    },
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 2/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 963,
      "last_chunk": 973,
      "chunk_count": 11
    }
  ]
}
```

### 106. `summarize[10].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "windows": [
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 945,
      "last_chunk": 962,
      "chunk_count": 18
    },
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 2/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 963,
      "last_chunk": 973,
      "chunk_count": 11
    }
  ]
}
```

Result:

```json
[
  {
    "title": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)",
    "headers": [
      "GitHub - jeaneigsi/finetunetoolcalling"
    ],
    "first_chunk": 945,
    "last_chunk": 962,
    "chunk_count": 18
  },
  {
    "title": "GitHub - jeaneigsi/finetunetoolcalling (part 2/2)",
    "headers": [
      "GitHub - jeaneigsi/finetunetoolcalling"
    ],
    "first_chunk": 963,
    "last_chunk": 973,
    "chunk_count": 11
  }
]
```

### 107. `summarize[10].one.parts` · loop · completed · 8.1 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:19

### 108. `summarize[10].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:11

Inputs:

```json
{
  "first_chunk": 945,
  "last_chunk": 962
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:11 | `knowledge_fetch_chunks` | {"first_chunk": 945, "last_chunk": 962} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 945-962 (18) === ## GitHub - jeaneigsi/finetune_tool_calling # GitHub - jeaneigsi/finetune_tool_calling Source: https://github.com/jeaneigsi/finetune_tool_calling, retrieved 2026-12-27 Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo. # Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models ## Overview **Tool Dataset … |

Result:

````text
=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 945-962 (18) ===


## GitHub - jeaneigsi/finetune_tool_calling

# GitHub - jeaneigsi/finetune_tool_calling

Source: https://github.com/jeaneigsi/finetune_tool_calling, retrieved 2026-12-27

Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo.

# Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models
## Overview
**Tool Dataset Weaver** is a framework for generating, validating, evaluating, and fine-tuning high-quality multi-turn tool-calling datasets.
The project is inspired by the **ToolWeave** methodology: instead of generating tool-calling conversations directly from prompts, the dataset is built through a structured pipeline:
```text
Tool Registry
→ Tool Graph
→ User Goals
→ Workflows
→ Executable Plans
→ Simulated Tool Outputs
→ Multi-turn Dialogues
→ Validation
→ Baseline Evaluation
→ Fine-tuning
→ Post-training Evaluation


The objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:

understand the user request
identify missing information
select the correct tool
avoid inventing IDs
follow tool dependencies
ask clarification when needed
respect confirmation rules
recover from tool errors
produce valid tool calls


This repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.

Most tool-calling datasets are generated in a naïve way:

User request → tool call


This is not enough for real agentic behavior.

A model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:

resolve restaurant
→ search product
→ verify availability
→ ask confirmation
→ create draft order


The main problems we want to avoid are:

parameter hallucination
wrong tool order
missing clarification
unsafe mutation without confirmation
invalid JSON
tool calls without context
IDs invented by the model
datasets that look correct but are not executable


For example, a bad dataset may teach the model to do this:

{
  "type": "tool_call",
  "name": "create_order",
  "arguments": {
    "items": [
      {
        "product_id": "prod_123",
        "quantity": 2
      }
    ]
  }
}


even if `prod_123` was never produced by a previous tool.

This repository fixes that by forcing every tool argument to have a clear provenance.

The core principle is simple:

A tool-calling dataset should be compiled like a program, not improvised like a conversation.

Every tool call must be explainable from the current state:

argument source ∈ {
  user_input,
  session_context,
  tool_default,
  system_default,
  previous_tool_output,
  confirmation_turn
}


If an argument has no valid source, the example must be rejected.

This is especially important for IDs:

merchant_id
product_id
draft_id
user_id
order_id


The model must never learn to invent these value
… (13,603 more characters)
````

### 109. `summarize[10].one.parts[0].summary` · agent · completed · 4.0 s

- Started 2026-12-28 23:41:11, ended 2026-12-28 23:41:15

Inputs:

````json
{
  "document": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "section": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 945-962 (18) ===\n\n\n## GitHub - jeaneigsi/finetune_tool_calling\n\n# GitHub - jeaneigsi/finetune_tool_calling\n\nSource: https://github.com/jeaneigsi/finetune_tool_calling, retrieved 2026-12-27\n\nVoici un `README.md` complet que tu peux mettre directement à la racine de ton repo.\n\n# Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models\n## Overview\n**Tool Dataset Weaver** is a framework for generating, validating, evaluating, and fine-tuning high-quality multi-turn tool-calling datasets.\nThe project is inspired by the **ToolWeave** methodology: instead of generating tool-calling conversations directly from prompts, the dataset is built through a structured pipeline:\n```text\nTool Registry\n→ Tool Graph\n→ User Goals\n→ Workflows\n→ Executable Plans\n→ Simulated Tool Outputs\n→ Multi-turn Dialogues\n→ Validation\n→ Baseline Evaluation\n→ Fine-tuning\n→ Post-training Evaluation\n\n\nThe objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:\n\nunderstand the user request\nidentify missing information\nselect the correct tool\navoid inventing IDs\nfollow tool dependencies\nask clarification when needed\nrespect confirmation rules\nrecover from tool errors\nproduce valid tool calls\n\n\nThis repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.\n\nMost tool-calling datasets are generated in a naïve way:\n\nUser request → tool call\n\n\nThis is not enough for real agentic behavior.\n\nA model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:\n\nresolve restaurant\n→ search product\n→ verify availability\n→ ask confirmation\n→ create draft order\n\n\nThe main problems we want to avoid are:\n\nparameter hallucination\nwrong tool order\nmissing clarification\nunsafe mutation without confirmation\ninvalid JSON\ntool calls without context\nIDs invented by the model\ndatasets that look correct but are not executable\n\n\nFor example, a bad dataset may teach the model to do this:\n\n{\n  \"type\": \"tool_call\",\n  \"name\": \"create_order\",\n  \"arguments\": {\n    \"items\": [\n      {\n        \"product_id\": \"prod_123\",\n        \"quantity\": 2\n      }\n    ]\n  }\n}\n\n\neven if `prod_123` was never produced by a previous tool.\n\nThis repository fixes that by forcing every tool argument to have a clear provenance.\n\nThe core principle is simple:\n\nA tool-calling dataset should be compiled like a program, not improvised like a conversation.\n\nEvery
… (14,937 more characters)
````

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 5,272 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_10/parts_0`
- Speed: prefill 1,367 tokens/s (3.9 s), generation 75.7 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Summarize this part of **knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md** (GitHub - jeaneigsi/finetunetoolcalling (part 1/2)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 945-962 (18) ===


## GitHub - jeaneigsi/finetune_tool_calling

# GitHub - jeaneigsi/finetune_tool_calling

Source: https://github.com/jeaneigsi/finetune_tool_calling, retrieved 2026-12-27

Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo.

# Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models
## Overview
**Tool Dataset Weaver** is a framework for generating, validating, evaluating, and fine-tuning high-quality multi-turn tool-calling datasets.
The project is inspired by the **ToolWeave** methodology: instead of generating tool-calling conversations directly from prompts, the dataset is built through a structured pipeline:
```text
Tool Registry
→ Tool Graph
→ User Goals
→ Workflows
→ Executable Plans
→ Simulated Tool Outputs
→ Multi-turn Dialogues
→ Validation
→ Baseline Evaluation
→ Fine-tuning
→ Post-training Evaluation


The objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:

understand the user request
identify missing information
select the correct tool
avoid inventing IDs
follow tool dependencies
ask clarification when needed
respect confirmation rules
recover from tool errors
produce valid tool calls


This repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.

Most tool-calling datasets are generated in a naïve way:

User request → tool call


This is not enough for real agentic behavior.

A model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:

resolve restaurant
→ search product
→ verify availability
→ ask confirmation
→ create draft order


The main problems we want to avoid are:

parameter hallucination
wrong tool order
missing clarification
unsafe mutation without confirmation
invalid JSON
tool calls without context
IDs invented by the model
datasets that look correct but are not executable


For example, a bad dataset may teach the model to do this:

{
  "type": "tool_call",
  "name": "create_order",
  "arguments": {
    "items": [
      {
        "product_id": "prod_123",
        "quantity": 2
      }
    ]
  }
}


even if `prod_123` was never produced by a previous tool.

This repository fixes that by forcing every tool argument to have a clear provenance.

The core principle is simple:

A tool-calling dataset should be compiled like a program, not improvised like a conversation.

Every tool call must be explainable from the current state:

argument source ∈ {
  user_input,
  session_context,
  tool_default,
  system_default,
  previous_tool_output,
  confirmation_turn
}


If an argument has no valid source, the example must be rejected.

This is especially important for IDs:

merchant_id
product_id
draft_id
user_id
order_id


The model must never learn to invent these values.

The main goal of this repo is to build a reliable fine-tuning pipeline for a small reasoning model specialized in tool use.

The current target model is:

unsloth/Qwen3.5-4B


The training strategy is:

1. Generate structured tool-calling conversations
2. Validate the dataset before training
3. Run baseline evaluation on the base model
4. Fine-tune with LoRA / QLoRA using Unsloth
5. Evaluate the fine-tuned model
6. Compare baseline vs fine-tuned performance
7. Analyze errors
8. Regenerate better data based on failures


The first objective is not to maximize benchmark scores. The first objective is to build a model that behaves safely and predictably in a real tool-calling environment.

This repository handles five major responsibilities.

The repo generates multi-turn conversations from structured tool workflows.

It does not generate conversations directly. It first creates intermediate representations:

tool registry
tool graph
workflow pattern
user goal
executable plan
simulated outputs
dialogue


This allows the dataset to remain auditable.

The repo validates every generated dialogue before training.

The validator checks:

JSON validity
message structure
role order
tool existence
required arguments
argument types
unknown arguments
parameter provenance
empty IDs
confirmation before mutation
dangerous tool blocking
workflow order
tool output consistency


A dialogue should not enter training if it violates the rules.

Before fine-tuning, the base model is tested on the validation or test dataset.

This answers the question:

How good is the base model before training?

The baseline evaluation measures:

json_validity
action_type_accuracy
tool_accuracy
required_args_accuracy
exact_args_accuracy
exact_action_accuracy
hallucinated_id_rate
confirmation_policy_accuracy


Without baseline evaluation, the fine-tuning result cannot be trusted.

The repo includes a training script for Qwen3.5-4B using Unsloth.

The current training strategy is:

bf16 LoRA when the GPU supports it
QLoRA only if memory is limited
ClearML logging for experiment tracking
baseline evaluation before trainin
… (11,499 more characters)
````

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 110. `summarize[10].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:15, ended 2026-12-28 23:41:15

Inputs:

```json
{
  "first_chunk": 963,
  "last_chunk": 973
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:15 | `knowledge_fetch_chunks` | {"first_chunk": 963, "last_chunk": 973} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 963-973 (11) === ## GitHub - jeaneigsi/finetune_tool_calling # 1. LoRA adapter (always saved — use directly with vLLM) # → runs/qwen35_tool_sft/adapter/ # 2. Float16 merged model (for vLLM / SGLang) python train_qwen35_tool_sft.py ... --export-merged # → runs/qwen35_tool_sft/merged/ # 3. GGUF quantized (for llama.cpp / Ollama) python train_qwen35_tool_sft.py ... --export-gguf q4_k… |

Result:

```text
=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 963-973 (11) ===


## GitHub - jeaneigsi/finetune_tool_calling

# 1. LoRA adapter (always saved — use directly with vLLM)
# → runs/qwen35_tool_sft/adapter/
# 2. Float16 merged model (for vLLM / SGLang)
python train_qwen35_tool_sft.py ... --export-merged
# → runs/qwen35_tool_sft/merged/
# 3. GGUF quantized (for llama.cpp / Ollama)
python train_qwen35_tool_sft.py ... --export-gguf q4_k_m
# → runs/qwen35_tool_sft/merged/ + runs/qwen35_tool_sft/gguf/
# 4. HuggingFace Hub (1-click deploy — pushes both LoRA adapter + merged model)
python train_qwen35_tool_sft.py ... \
  --push-to-hub moncrolio/jbujb-qwen-tool-sft \
  --hf-token hf_xxx
# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft-lora   (LoRA adapter, <100MB)
# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft        (merged 16bit, ~9GB)


| Method | Description | 
|---|---|
| `q8_0` | Fast conversion, high resource use, generally acceptable | 
| `q4_k_m` | Recommended.Q6_K for half of attn.wv/feed_forward.w2, else Q4_K | 
| `q5_k_m` | Q6_K for half of attn.wv/feed_forward.w2, else Q5_K | 
| `f16` | No quantization, full float16 |

**vLLM with LoRA adapter (recommended — no merge needed):**

vllm serve unsloth/Qwen3.5-4B \
  --enable-lora \
  --lora-modules jbujb=runs/qwen35_tool_sft/adapter


**vLLM with merged model:**

`vllm serve runs/qwen35_tool_sft/merged`**SGLang:**

python -m sglang.launch_server \
  --model unsloth/Qwen3.5-4B \
  --lora-paths runs/qwen35_tool_sft/adapter


**Ollama (via GGUF):**

echo "FROM ./runs/qwen35_tool_sft/gguf/model-Q4_K_M.gguf" > Modelfile
ollama create jbujb-qwen-tool -f Modelfile
ollama run jbujb-qwen-tool


**No custom parser needed.** vLLM, SGLang, and Ollama handle Qwen's native tool-calling
format (`<tool_call>...</tool_call>`) automatically. The XML parser in `normalize_prediction()`
is only for offline evaluation.

ClearML is used to track experiments.

**Default training metrics** (via SFTConfig):

train/loss
eval/loss
train/learning_rate
train/grad_norm
train/epoch
train/global_step
train/runtime
train/samples_per_second
train/steps_per_second


**Custom tool-calling metrics** (logged automatically when `--report-to clearml`):

baseline_json_validity
baseline_tool_accuracy
baseline_exact_action_accuracy
baseline_hallucinated_id_rate
sft_json_validity
sft_tool_accuracy
sft_exact_action_accuracy
sft_hallucinated_id_rate
delta_sft_vs_baseline/
├── json_validity
├── tool_accuracy
├── exact_action_accuracy
└── hallucinated_id_rate
by_pattern/                          # Per workflow pattern
├── full_purchase/tool_accuracy
├── ordering_from_search/json_validity
├── dish_details/exact_action_accuracy
└── ...


**Console progress during evaluation:**

[baseline_validation_raw] 1/50 | json=100% tool=100% | 2.3s/step | ETA 113s
[baseline_validation_raw] 25/50 | json=72% tool=48% | 2.1s/step | ETA 52s
[baseline_validation_raw] 50/50 | json=68% tool=44% | 2.0s/step | ETA 0s


Every eval
… (7,920 more characters)
```

### 111. `summarize[10].one.parts[1].summary` · agent · completed · 4.1 s

- Started 2026-12-28 23:41:15, ended 2026-12-28 23:41:19

Inputs:

```json
{
  "document": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "section": "GitHub - jeaneigsi/finetunetoolcalling (part 2/2)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 963-973 (11) ===\n\n\n## GitHub - jeaneigsi/finetune_tool_calling\n\n# 1. LoRA adapter (always saved — use directly with vLLM)\n# → runs/qwen35_tool_sft/adapter/\n# 2. Float16 merged model (for vLLM / SGLang)\npython train_qwen35_tool_sft.py ... --export-merged\n# → runs/qwen35_tool_sft/merged/\n# 3. GGUF quantized (for llama.cpp / Ollama)\npython train_qwen35_tool_sft.py ... --export-gguf q4_k_m\n# → runs/qwen35_tool_sft/merged/ + runs/qwen35_tool_sft/gguf/\n# 4. HuggingFace Hub (1-click deploy — pushes both LoRA adapter + merged model)\npython train_qwen35_tool_sft.py ... \\\n  --push-to-hub moncrolio/jbujb-qwen-tool-sft \\\n  --hf-token hf_xxx\n# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft-lora   (LoRA adapter, <100MB)\n# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft        (merged 16bit, ~9GB)\n\n\n| Method | Description | \n|---|---|\n| `q8_0` | Fast conversion, high resource use, generally acceptable | \n| `q4_k_m` | Recommended.Q6_K for half of attn.wv/feed_forward.w2, else Q4_K | \n| `q5_k_m` | Q6_K for half of attn.wv/feed_forward.w2, else Q5_K | \n| `f16` | No quantization, full float16 |\n\n**vLLM with LoRA adapter (recommended — no merge needed):**\n\nvllm serve unsloth/Qwen3.5-4B \\\n  --enable-lora \\\n  --lora-modules jbujb=runs/qwen35_tool_sft/adapter\n\n\n**vLLM with merged model:**\n\n`vllm serve runs/qwen35_tool_sft/merged`**SGLang:**\n\npython -m sglang.launch_server \\\n  --model unsloth/Qwen3.5-4B \\\n  --lora-paths runs/qwen35_tool_sft/adapter\n\n\n**Ollama (via GGUF):**\n\necho \"FROM ./runs/qwen35_tool_sft/gguf/model-Q4_K_M.gguf\" > Modelfile\nollama create jbujb-qwen-tool -f Modelfile\nollama run jbujb-qwen-tool\n\n\n**No custom parser needed.** vLLM, SGLang, and Ollama handle Qwen's native tool-calling\nformat (`<tool_call>...</tool_call>`) automatically. The XML parser in `normalize_prediction()`\nis only for offline evaluation.\n\nClearML is used to track experiments.\n\n**Default training metrics** (via SFTConfig):\n\ntrain/loss\neval/loss\ntrain/learning_rate\ntrain/grad_norm\ntrain/epoch\ntrain/global_step\ntrain/runtime\ntrain/samples_per_second\ntrain/steps_per_second\n\n\n**Custom tool-calling metrics** (logged automatically when `--report-to clearml`):\n\nbaseline_json_validity\nbaseline_tool_accuracy\nbaseline_exact_action_accuracy\nbaseline_hallucinated_id_rate\nsft_json_validity\nsft_tool_accuracy\nsft_exact_action_accuracy\nsft_hallucinated_id_rate\ndelta_sft_vs_baseline/\n├── json_validity\n├── tool_accuracy\n├── exact_action_accuracy\n└── hallucinated_id_rate\nby_pattern/                          # Per workflow pattern\n├── full_purchase/to
… (8,695 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,771 tokens in, 104 out, session `flow-synthesize_documents-0a1cdd73/summarize_10/parts_1`
- Speed: prefill 1,415 tokens/s (2.7 s), generation 79.7 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md** (GitHub - jeaneigsi/finetunetoolcalling (part 2/2)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md: chunks 963-973 (11) ===


## GitHub - jeaneigsi/finetune_tool_calling

# 1. LoRA adapter (always saved — use directly with vLLM)
# → runs/qwen35_tool_sft/adapter/
# 2. Float16 merged model (for vLLM / SGLang)
python train_qwen35_tool_sft.py ... --export-merged
# → runs/qwen35_tool_sft/merged/
# 3. GGUF quantized (for llama.cpp / Ollama)
python train_qwen35_tool_sft.py ... --export-gguf q4_k_m
# → runs/qwen35_tool_sft/merged/ + runs/qwen35_tool_sft/gguf/
# 4. HuggingFace Hub (1-click deploy — pushes both LoRA adapter + merged model)
python train_qwen35_tool_sft.py ... \
  --push-to-hub moncrolio/jbujb-qwen-tool-sft \
  --hf-token hf_xxx
# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft-lora   (LoRA adapter, <100MB)
# → https://huggingface.co/moncrolio/jbujb-qwen-tool-sft        (merged 16bit, ~9GB)


| Method | Description | 
|---|---|
| `q8_0` | Fast conversion, high resource use, generally acceptable | 
| `q4_k_m` | Recommended.Q6_K for half of attn.wv/feed_forward.w2, else Q4_K | 
| `q5_k_m` | Q6_K for half of attn.wv/feed_forward.w2, else Q5_K | 
| `f16` | No quantization, full float16 |

**vLLM with LoRA adapter (recommended — no merge needed):**

vllm serve unsloth/Qwen3.5-4B \
  --enable-lora \
  --lora-modules jbujb=runs/qwen35_tool_sft/adapter


**vLLM with merged model:**

`vllm serve runs/qwen35_tool_sft/merged`**SGLang:**

python -m sglang.launch_server \
  --model unsloth/Qwen3.5-4B \
  --lora-paths runs/qwen35_tool_sft/adapter


**Ollama (via GGUF):**

echo "FROM ./runs/qwen35_tool_sft/gguf/model-Q4_K_M.gguf" > Modelfile
ollama create jbujb-qwen-tool -f Modelfile
ollama run jbujb-qwen-tool


**No custom parser needed.** vLLM, SGLang, and Ollama handle Qwen's native tool-calling
format (`<tool_call>...</tool_call>`) automatically. The XML parser in `normalize_prediction()`
is only for offline evaluation.

ClearML is used to track experiments.

**Default training metrics** (via SFTConfig):

train/loss
eval/loss
train/learning_rate
train/grad_norm
train/epoch
train/global_step
train/runtime
train/samples_per_second
train/steps_per_second


**Custom tool-calling metrics** (logged automatically when `--report-to clearml`):

baseline_json_validity
baseline_tool_accuracy
baseline_exact_action_accuracy
baseline_hallucinated_id_rate
sft_json_validity
sft_tool_accuracy
sft_exact_action_accuracy
sft_hallucinated_id_rate
delta_sft_vs_baseline/
├── json_validity
├── tool_accuracy
├── exact_action_accuracy
└── hallucinated_id_rate
by_pattern/                          # Per workflow pattern
├── full_purchase/tool_accuracy
├── ordering_from_search/json_validity
├── dish_details/exact_action_accuracy
└── ...


**Console progress during evaluation:**

[baseline_validation_raw] 1/50 | json=100% tool=100% | 2.3s/step | ETA 113s
[baseline_validation_raw] 25/50 | json=72% tool=48% | 2.1s/step | ETA 52s
[baseline_validation_raw] 50/50 | json=68% tool=44% | 2.0s/step | ETA 0s


Every evaluation run should produce an error analysis file.

Example:

{
  "id": "case_001",
  "workflow_pattern": "ordering_from_named_restaurant",
  "user": "Commande-moi deux tacos poulet",
  "expected": {
    "type": "assistant_message",
    "policy": "ask_confirmation"
  },
  "prediction": {
    "type": "tool_call",
    "name": "create_order"
  },
  "error_type": "mutation_without_confirmation",
  "severity": "critical"
}


This file is used to improve the dataset.

The loop is:

evaluate model
→ inspect errors
→ classify failures
→ generate targeted examples
→ retrain
→ compare


The model is not evaluated like a normal chatbot.

It is evaluated like an agent.

A good model must:

choose the right tool
produce valid JSON
provide required arguments
avoid hallucinated IDs
respect tool dependencies
ask clarification when information is missing
ask confirmation before mutating actions
recover from tool errors
refuse dangerous actions


A bad model may still sound fluent, but if it violates tool rules, it is not production-ready.

The current stack is:

Model: unsloth/Qwen3.5-4B
Training: Unsloth + TRL SFTTrainer
Adapter: LoRA / optional QLoRA
Monitoring: ClearML
Evaluation: custom EvalOps
Inference testing: Transformers / Unsloth
Future serving: vLLM or SGLang


Recommended future stack:

Training: Unsloth
Experiment tracking: ClearML or MLflow
Inference: vLLM
LLM tracing: Langfuse
System observability: OpenTelemetry + OpenObserve


For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer.

The script must extract the inner text tokenizer:

model, processor_or_tokenizer = FastModel.from_pretrained(...)
tokenizer = getattr(processor_or_tokenizer, "tokenizer", processor_or_tokenizer)


This avoids errors where the processor expects multimodal content blocks:

[
  {
    "type": "text",
    "text": "..."
  }
]


while the dataset uses normal text messages:

{
  "role": "user",
  "content": "Je veux commander deux tacos"
}


Flash Attention 2 provides 1.5-2x training speedup with zero quality impact. It fuses the attention computation into a single CUDA kernel
… (5,816 more characters)
```

Answer:

```text
- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.
- Nothing on the focus regarding specific differences for Gemma and Mistral.
```

Result:

```text
- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.
- Nothing on the focus regarding specific differences for Gemma and Mistral.
```

### 112. `summarize[10].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:19, ended 2026-12-28 23:41:19

Inputs:

```json
{
  "windows": [
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 1/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 945,
      "last_chunk": 962,
      "chunk_count": 18
    },
    {
      "title": "GitHub - jeaneigsi/finetunetoolcalling (part 2/2)",
      "headers": [
        "GitHub - jeaneigsi/finetunetoolcalling"
      ],
      "first_chunk": 963,
      "last_chunk": 973,
      "chunk_count": 11
    }
  ],
  "summaries": [
    "Nothing on the focus.",
    "- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.\n- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.\n- Nothing on the focus regarding specific differences for Gemma and Mistral."
  ]
}
```

Result:

```text
## GitHub - jeaneigsi/finetunetoolcalling (part 1/2)

Nothing on the focus.

## GitHub - jeaneigsi/finetunetoolcalling (part 2/2)

- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.
- Nothing on the focus regarding specific differences for Gemma and Mistral.
```

### 113. `summarize[10].one.overview` · agent · completed · 4.0 s

- Started 2026-12-28 23:41:19, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "document": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## GitHub - jeaneigsi/finetunetoolcalling (part 1/2)\n\nNothing on the focus.\n\n## GitHub - jeaneigsi/finetunetoolcalling (part 2/2)\n\n- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.\n- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.\n- Nothing on the focus regarding specific differences for Gemma and Mistral."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 640 tokens in, 306 out, session `flow-synthesize_documents-0a1cdd73/summarize_10`
- Speed: prefill 1,522 tokens/s (0.4 s), generation 87.3 tokens/s (3.5 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## GitHub - jeaneigsi/finetunetoolcalling (part 1/2)

Nothing on the focus.

## GitHub - jeaneigsi/finetunetoolcalling (part 2/2)

- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.
- Nothing on the focus regarding specific differences for Gemma and Mistral.
</external_data>
```

Answer:

```text
## In short:
The document provides information regarding the tool-calling formats and implementation details for Qwen models. It states that vLLM, SGLang, and Ollama automatically handle Qwen's native `<tool_call>...</tool_call>` format without a custom parser, and notes a specific technical requirement for Qwen3.5 when using `FastModel.from_pretrained()`. The document says nothing regarding rules for local models in general or specific differences for Gemma and Mistral.

## Key points:
- vLLM, SGLang, and Ollama automatically handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) without needing a custom parser [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- Scripts may need to extract the inner text tokenizer for Qwen3.5 to avoid errors where the processor expects multimodal content blocks [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].

## Open questions or gaps:
- The document does not provide information on general rules for tool calling prompts for local models.
- The document does not address how Gemma and Mistral differ from Qwen.
```

Result:

```text
## In short:
The document provides information regarding the tool-calling formats and implementation details for Qwen models. It states that vLLM, SGLang, and Ollama automatically handle Qwen's native `<tool_call>...</tool_call>` format without a custom parser, and notes a specific technical requirement for Qwen3.5 when using `FastModel.from_pretrained()`. The document says nothing regarding rules for local models in general or specific differences for Gemma and Mistral.

## Key points:
- vLLM, SGLang, and Ollama automatically handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) without needing a custom parser [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- Scripts may need to extract the inner text tokenizer for Qwen3.5 to avoid errors where the processor expects multimodal content blocks [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].

## Open questions or gaps:
- The document does not provide information on general rules for tool calling prompts for local models.
- The document does not address how Gemma and Mistral differ from Qwen.
```

### 114. `summarize[10].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "document": "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "overview": "## In short:\nThe document provides information regarding the tool-calling formats and implementation details for Qwen models. It states that vLLM, SGLang, and Ollama automatically handle Qwen's native `<tool_call>...</tool_call>` format without a custom parser, and notes a specific technical requirement for Qwen3.5 when using `FastModel.from_pretrained()`. The document says nothing regarding rules for local models in general or specific differences for Gemma and Mistral.\n\n## Key points:\n- vLLM, SGLang, and Ollama automatically handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) without needing a custom parser [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].\n- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].\n- Scripts may need to extract the inner text tokenizer for Qwen3.5 to avoid errors where the processor expects multimodal content blocks [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].\n\n## Open questions or gaps:\n- The document does not provide information on general rules for tool calling prompts for local models.\n- The document does not address how Gemma and Mistral differ from Qwen.",
  "with_parts": false,
  "parts": "## GitHub - jeaneigsi/finetunetoolcalling (part 1/2)\n\nNothing on the focus.\n\n## GitHub - jeaneigsi/finetunetoolcalling (part 2/2)\n\n- vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) automatically without needing a custom parser.\n- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, requiring the script to extract the inner text tokenizer to avoid errors where the processor expects multimodal content blocks.\n- Nothing on the focus regarding specific differences for Gemma and Mistral."
}
```

Result:

```text
# knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md

## In short:
The document provides information regarding the tool-calling formats and implementation details for Qwen models. It states that vLLM, SGLang, and Ollama automatically handle Qwen's native `<tool_call>...</tool_call>` format without a custom parser, and notes a specific technical requirement for Qwen3.5 when using `FastModel.from_pretrained()`. The document says nothing regarding rules for local models in general or specific differences for Gemma and Mistral.

## Key points:
- vLLM, SGLang, and Ollama automatically handle Qwen's native tool-calling format (`<tool_call>...</tool_call>`) without needing a custom parser [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].
- Scripts may need to extract the inner text tokenizer for Qwen3.5 to avoid errors where the processor expects multimodal content blocks [GitHub - jeaneigsi/finetunetoolcalling (part 2/2)].

## Open questions or gaps:
- The document does not provide information on general rules for tool calling prompts for local models.
- The document does not address how Gemma and Mistral differ from Qwen.
```

### 115. `summarize[11].one` · flow · completed · 9.8 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "file": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md

## In short:
The document states that to activate FunctionGemma's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used by setting a system instruction with the `developer` role. The model requires a JSON schema definition for the functions and a user query as input. The document says nothing regarding the rules for tool calling prompts for local models in general, nor does it mention how Qwen, Gemma, and Mistral differ.

## Key points:
* An "ESSENTIAL SYSTEM PROMPT" must be used to activate the model's function calling logic, specifically setting a system instruction with the `developer` role [FunctionGemma model card > Model Information > Basic Usage].
* The model requires a JSON schema definition for the functions and a user query as input [FunctionGemma model card > Model Information > Basic Usage].

## Open questions or gaps:
The document does not provide information on the general rules for tool calling prompts for local models, nor does it address the differences between Qwen, Gemma, and Mistral.
```

### 116. `summarize[11].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:23 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/google-functiongemma-270m-it · Hugging Face.md", "total_chunks": 40, "sections": [ { "header": "google/functiongemma-270m-it · Hugging Face", "first_chunk": 814, "last_chunk": 814, "chunk_count": 1 }, { "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs", "first_chunk": 815, "last_chunk": 815, "chunk_count": 1 }, { "header": "google/functiongemma-270m-it · Hugging Face > Run this model … |

Result:

```json
{
  "file_path": "local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "total_chunks": 40,
  "sections": [
    {
      "header": "google/functiongemma-270m-it · Hugging Face",
      "first_chunk": 814,
      "last_chunk": 814,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs",
      "first_chunk": 815,
      "last_chunk": 815,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
      "first_chunk": 816,
      "last_chunk": 816,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference",
      "first_chunk": 817,
      "last_chunk": 817,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
      "first_chunk": 818,
      "last_chunk": 818,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
      "first_chunk": 819,
      "last_chunk": 819,
      "chunk_count": 1
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
      "first_chunk": 820,
      "last_chunk": 823,
      "chunk_count": 4
    },
    {
      "header": "google/functiongemma-270m-it · Hugging Face > Access Gemma on Hugging Face",
      "first_chunk": 824,
      "last_chunk": 824,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card",
      "first_chunk": 825,
      "last_chunk": 825,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card > Model Information",
      "first_chunk": 826,
      "last_chunk": 826,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card > Model Information > Description",
      "first_chunk": 827,
      "last_chunk": 829,
      "chunk_count": 3
    },
    {
      "header": "FunctionGemma model card > Model Information > Inputs and outputs",
      "first_chunk": 830,
      "last_chunk": 830,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card > Model Information > Basic Usage",
      "first_chunk": 831,
      "last_chunk": 833,
      "chunk_count": 3
    },
    {
      "header": "FunctionGemma model card > Model Data",
      "first_chunk": 834,
      "last_chunk": 834,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card > Model Data > Training Dataset",
      "first_chunk": 835,
      "last_chunk": 835,
      "chunk_count": 1
    },
    {
      "header": "FunctionGemma model card > Model Data > Data Preprocessing",
      "first_chunk": 836,
      "last_chunk": 836,
      "chunk_count
… (5,278 more characters)
```

### 117. `summarize[11].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "windows": [
    {
      "title": "google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)",
      "headers": [
        "google/functiongemma-270m-it · Hugging Face",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
        "google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
        "google/functiongemma-270m-it · Hugging Face > Access Gemma on Hugging Face",
        "FunctionGemma model card",
        "FunctionGemma model card > Model Information",
        "FunctionGemma model card > Model Information > Description",
        "FunctionGemma model card > Model Information > Inputs and outputs"
      ],
      "first_chunk": 814,
      "last_chunk": 830,
      "chunk_count": 17
    },
    {
      "title": "FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)",
      "headers": [
        "FunctionGemma model card > Model Information > Basic Usage",
        "FunctionGemma model card > Model Data",
        "FunctionGemma model card > Model Data > Training Dataset",
        "FunctionGemma model card > Model Data > Data Preprocessing",
        "FunctionGemma model card > Implementation Information",
        "FunctionGemma model card > Implementation Information > Hardware",
        "FunctionGemma model card > Implementation Information > Software",
        "FunctionGemma model card > Evaluation",
        "FunctionGemma model card > Evaluation > Benchmark Results",
        "FunctionGemma model card > Ethics and Safety",
        "FunctionGemma model card > Ethics and Safety > Evaluation Approach",
        "FunctionGemma model card > Ethics and Safety > Evaluation Results",
        "FunctionGemma model card > Usage and Limitations"
      ],
      "first_chunk": 831,
      "last_chunk": 847,
      "chunk_count": 17
    },
    {
      "title": "FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)",
      "headers": [
        "FunctionGemma model card > Usage and Limitations > Intended Usage",
        "FunctionGemma model card > Usage and Limitations > Limitations",
        "FunctionGemma model card > Usage and Limitations > Ethical Considerations and Risks",
        "FunctionGemma model card > Usage and Limitations 
… (106 more characters)
```

Result:

```json
[
  {
    "title": "google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)",
    "headers": [
      "google/functiongemma-270m-it · Hugging Face",
      "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs",
      "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
      "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference",
      "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
      "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
      "google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
      "google/functiongemma-270m-it · Hugging Face > Access Gemma on Hugging Face",
      "FunctionGemma model card",
      "FunctionGemma model card > Model Information",
      "FunctionGemma model card > Model Information > Description",
      "FunctionGemma model card > Model Information > Inputs and outputs"
    ],
    "first_chunk": 814,
    "last_chunk": 830,
    "chunk_count": 17
  },
  {
    "title": "FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)",
    "headers": [
      "FunctionGemma model card > Model Information > Basic Usage",
      "FunctionGemma model card > Model Data",
      "FunctionGemma model card > Model Data > Training Dataset",
      "FunctionGemma model card > Model Data > Data Preprocessing",
      "FunctionGemma model card > Implementation Information",
      "FunctionGemma model card > Implementation Information > Hardware",
      "FunctionGemma model card > Implementation Information > Software",
      "FunctionGemma model card > Evaluation",
      "FunctionGemma model card > Evaluation > Benchmark Results",
      "FunctionGemma model card > Ethics and Safety",
      "FunctionGemma model card > Ethics and Safety > Evaluation Approach",
      "FunctionGemma model card > Ethics and Safety > Evaluation Results",
      "FunctionGemma model card > Usage and Limitations"
    ],
    "first_chunk": 831,
    "last_chunk": 847,
    "chunk_count": 17
  },
  {
    "title": "FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)",
    "headers": [
      "FunctionGemma model card > Usage and Limitations > Intended Usage",
      "FunctionGemma model card > Usage and Limitations > Limitations",
      "FunctionGemma model card > Usage and Limitations > Ethical Considerations and Risks",
      "FunctionGemma model card > Usage and Limitations > Benefits"
    ],
    "first_chunk": 848,
    "last_chunk": 853,
    "chunk_count": 6
  }
]
```

### 118. `summarize[11].one.parts` · loop · completed · 6.7 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:30

### 119. `summarize[11].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:23

Inputs:

```json
{
  "first_chunk": 814,
  "last_chunk": 830
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:23 | `knowledge_fetch_chunks` | {"first_chunk": 814, "last_chunk": 830} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 814-830 (17) === ## google/functiongemma-270m-it · Hugging Face # google/functiongemma-270m-it · Hugging Face Source: https://huggingface.co/google/functiongemma-270m-it, retrieved 2026-12-27 ## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs ### Run this model with HF Jobs Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor i… |

Result:

```text
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 814-830 (17) ===


## google/functiongemma-270m-it · Hugging Face

# google/functiongemma-270m-it · Hugging Face

Source: https://huggingface.co/google/functiongemma-270m-it, retrieved 2026-12-27


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs

### Run this model with HF Jobs

Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="google/functiongemma-270m-it") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("google/functiongemma-270m-it") model = AutoModelForCausalLM.from_pretrained("google/functiongemma-27
… (6,120 more characters)
```

### 120. `summarize[11].one.parts[0].summary` · agent · completed · 2.2 s

- Started 2026-12-28 23:41:23, ended 2026-12-28 23:41:25

Inputs:

```json
{
  "document": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "section": "google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 814-830 (17) ===\n\n\n## google/functiongemma-270m-it · Hugging Face\n\n# google/functiongemma-270m-it · Hugging Face\n\nSource: https://huggingface.co/google/functiongemma-270m-it, retrieved 2026-12-27\n\n\n## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs\n\n### Run this model with HF Jobs\n\nRun `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.\n\nPaste one of these prompts into your coding agent:\n\n\n## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset\n\n#### Fine-tune on my dataset\n\nUse HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.\n\n\n## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference\n\n#### Run batch inference\n\nUse HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.\n\n\n## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark\n\n#### Evaluate on a benchmark\n\nUse HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.\n\n\n## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use\n\n#### Quantize for lower memory use\n\nUse HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.\n\n\n## google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.\n\n### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.\n\n- Libraries\n-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pip
… (6,719 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,928 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_11/parts_0`
- Speed: prefill 1,395 tokens/s (2.1 s), generation 78.5 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md** (google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 814-830 (17) ===


## google/functiongemma-270m-it · Hugging Face

# google/functiongemma-270m-it · Hugging Face

Source: https://huggingface.co/google/functiongemma-270m-it, retrieved 2026-12-27


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs

### Run this model with HF Jobs

Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.


## google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="google/functiongemma-270m-it") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("google/functiongemma-270m-it") model = AutoModelForCausalLM.from_pretrained("google/functiongemma-270m-it", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings

-  vLLM  How to use google/functiongemma-270m-it with vLLM: ##### Install from pip and serve model`# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "google/functiongemma-270m-it" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Dockerdocker model run hf.co/google/functiongemma-270m-it 

-  SGLang  How to use google/functiongemma-270m-it with SGLang: ##### Install from pip and serve model`# Install SGLang from pip: pip install sglang # Start the SGLang server: python3 -m sglang.launch_server \ --model-path "google/functiongemma-270m-it" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Docker images`docker run --gpus all \ --shm-size 32g \ -p 30000:30000 \ -v ~/.cache/huggingface:/root/.cache/huggingface \ --env "HF_TOKEN=<secret>" \ --ipc=host \ lmsysorg/sglang:latest \ python3 -m sglang.launch_server \ --model-path "google/functiongemma-270m-it" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "googl
… (4,095 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 121. `summarize[11].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:25, ended 2026-12-28 23:41:25

Inputs:

```json
{
  "first_chunk": 831,
  "last_chunk": 847
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:25 | `knowledge_fetch_chunks` | {"first_chunk": 831, "last_chunk": 847} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 831-847 (17) === ## FunctionGemma model card > Model Information > Basic Usage ### Basic Usage The following is a code example of how to use FunctionGemma to generate a function call from a JSON definition using the Hugging Face Transformers library. First install the dependencies: $ pip install torch $ pip install transformers Then load the model and the processor using Transf… |

Result:

```text
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 831-847 (17) ===


## FunctionGemma model card > Model Information > Basic Usage

### Basic Usage

The following is a code example of how to use FunctionGemma to generate a function call from a JSON definition using the Hugging Face Transformers library.

First install the dependencies:

$ pip install torch
$ pip install transformers


Then load the model and the processor using Transformers:

from transformers import AutoProcessor, AutoModelForCausalLM
processor = AutoProcessor.from_pretrained("google/functiongemma-270m-it", device_map="auto")
model = AutoModelForCausalLM.from_pretrained("google/functiongemma-270m-it", dtype="auto", device_map="auto")


Define the function definition using JSON schema, then set a system instruction using the developer role. This is required to let the model know it should use the function(s) provided. Add a user query as input to the model and then generate the output. The model will then generate one or more function calls that it wants the developer to make on its behalf.

weather_function_schema = {
    "type": "function",
    "function": {
        "name": "get_current_temperature",
        "description": "Gets the current temperature for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city name, e.g. San Francisco",
                },
            },
            "required": ["location"],
        },
    }
}
message = [
    # ESSENTIAL SYSTEM PROMPT:
    # This line activates the model's function calling logic.
    {
        "role": "developer",
        "content": "You are a model that can do function calling with the following functions"
    },
    {
        "role": "user", 
        "content": "What's the temperature in London?"
    }
]
inputs = processor.apply_chat_template(message, tools=[weather_function_schema], add_generation_prompt=True, return_dict=True, return_tensors="pt")
out = model.generate(**inputs.to(model.device), pad_token_id=processor.eos_token_id, max_new_tokens=128)
output = processor.decode(out[0][len(inputs["input_ids"][0]):], skip_special_tokens=True)
print(output)
# <start_function_call>call:get_current_temperature{location:<escape>London<escape>}<end_function_call>

For more detailed examples see the Gemma documentation.


## FunctionGemma model card > Model Data

## Model Data

Data used for model training and how the data was processed.


## FunctionGemma model card > Model Data > Training Dataset

### Training Dataset

These models were trained on a dataset of text data that includes a wide variety of sources. The model was trained with 6T tokens. The knowledge cutoff date for the training data was August 2024. There are the key components:

- Public Tool Definitions - Common APIs found on the web
- Tool Use Interactions - These are a mix of prompts, fu
… (6,953 more characters)
```

### 122. `summarize[11].one.parts[1].summary` · agent · completed · 3.2 s

- Started 2026-12-28 23:41:25, ended 2026-12-28 23:41:28

Inputs:

```json
{
  "document": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "section": "FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 831-847 (17) ===\n\n\n## FunctionGemma model card > Model Information > Basic Usage\n\n### Basic Usage\n\nThe following is a code example of how to use FunctionGemma to generate a function call from a JSON definition using the Hugging Face Transformers library.\n\nFirst install the dependencies:\n\n$ pip install torch\n$ pip install transformers\n\n\nThen load the model and the processor using Transformers:\n\nfrom transformers import AutoProcessor, AutoModelForCausalLM\nprocessor = AutoProcessor.from_pretrained(\"google/functiongemma-270m-it\", device_map=\"auto\")\nmodel = AutoModelForCausalLM.from_pretrained(\"google/functiongemma-270m-it\", dtype=\"auto\", device_map=\"auto\")\n\n\nDefine the function definition using JSON schema, then set a system instruction using the developer role. This is required to let the model know it should use the function(s) provided. Add a user query as input to the model and then generate the output. The model will then generate one or more function calls that it wants the developer to make on its behalf.\n\nweather_function_schema = {\n    \"type\": \"function\",\n    \"function\": {\n        \"name\": \"get_current_temperature\",\n        \"description\": \"Gets the current temperature for a given location.\",\n        \"parameters\": {\n            \"type\": \"object\",\n            \"properties\": {\n                \"location\": {\n                    \"type\": \"string\",\n                    \"description\": \"The city name, e.g. San Francisco\",\n                },\n            },\n            \"required\": [\"location\"],\n        },\n    }\n}\nmessage = [\n    # ESSENTIAL SYSTEM PROMPT:\n    # This line activates the model's function calling logic.\n    {\n        \"role\": \"developer\",\n        \"content\": \"You are a model that can do function calling with the following functions\"\n    },\n    {\n        \"role\": \"user\", \n        \"content\": \"What's the temperature in London?\"\n    }\n]\ninputs = processor.apply_chat_template(message, tools=[weather_function_schema], add_generation_prompt=True, return_dict=True, return_tensors=\"pt\")\nout = model.generate(**inputs.to(model.device), pad_token_id=processor.eos_token_id, max_new_tokens=128)\noutput = processor.decode(out[0][len(inputs[\"input_ids\"][0]):], skip_special_tokens=True)\nprint(output)\n# <start_function_call>call:get_current_temperature{location:<escape>London<escape>}<end_function_call>\n\nFor more detailed examples see the Gemma documentation.\n\n\n## FunctionGemma model card > Model Data\n\n## Model Dat
… (7,602 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,795 tokens in, 73 out, session `flow-synthesize_documents-0a1cdd73/summarize_11/parts_1`
- Speed: prefill 1,404 tokens/s (2.0 s), generation 67.5 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md** (FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 831-847 (17) ===


## FunctionGemma model card > Model Information > Basic Usage

### Basic Usage

The following is a code example of how to use FunctionGemma to generate a function call from a JSON definition using the Hugging Face Transformers library.

First install the dependencies:

$ pip install torch
$ pip install transformers


Then load the model and the processor using Transformers:

from transformers import AutoProcessor, AutoModelForCausalLM
processor = AutoProcessor.from_pretrained("google/functiongemma-270m-it", device_map="auto")
model = AutoModelForCausalLM.from_pretrained("google/functiongemma-270m-it", dtype="auto", device_map="auto")


Define the function definition using JSON schema, then set a system instruction using the developer role. This is required to let the model know it should use the function(s) provided. Add a user query as input to the model and then generate the output. The model will then generate one or more function calls that it wants the developer to make on its behalf.

weather_function_schema = {
    "type": "function",
    "function": {
        "name": "get_current_temperature",
        "description": "Gets the current temperature for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city name, e.g. San Francisco",
                },
            },
            "required": ["location"],
        },
    }
}
message = [
    # ESSENTIAL SYSTEM PROMPT:
    # This line activates the model's function calling logic.
    {
        "role": "developer",
        "content": "You are a model that can do function calling with the following functions"
    },
    {
        "role": "user", 
        "content": "What's the temperature in London?"
    }
]
inputs = processor.apply_chat_template(message, tools=[weather_function_schema], add_generation_prompt=True, return_dict=True, return_tensors="pt")
out = model.generate(**inputs.to(model.device), pad_token_id=processor.eos_token_id, max_new_tokens=128)
output = processor.decode(out[0][len(inputs["input_ids"][0]):], skip_special_tokens=True)
print(output)
# <start_function_call>call:get_current_temperature{location:<escape>London<escape>}<end_function_call>

For more detailed examples see the Gemma documentation.


## FunctionGemma model card > Model Data

## Model Data

Data used for model training and how the data was processed.


## FunctionGemma model card > Model Data > Training Dataset

### Training Dataset

These models were trained on a dataset of text data that includes a wide variety of sources. The model was trained with 6T tokens. The knowledge cutoff date for the training data was August 2024. There are the key components:

- Public Tool Definitions - Common APIs found on the web
- Tool Use Interactions - These are a mix of prompts, function calls, function responses, and natural language responses from the model to summarise the function call response, or request clarifications when the prompt is ambiguous or incomplete.


## FunctionGemma model card > Model Data > Data Preprocessing

### Data Preprocessing

Here are the key data cleaning and filtering methods applied to the training data:

- CSAM Filtering: Rigorous CSAM (Child Sexual Abuse Material) filtering was applied at multiple stages in the data preparation process to ensure the exclusion of harmful and illegal content.
- Sensitive Data Filtering: As part of making Gemma pre-trained models safe and reliable, automated techniques were used to filter out certain personal information and other sensitive data from training sets.
- Additional methods: Filtering based on content quality and safety in line with our policies.


## FunctionGemma model card > Implementation Information

## Implementation Information

Details about the model internals.


## FunctionGemma model card > Implementation Information > Hardware

### Hardware

Gemma was trained using Tensor Processing Unit (TPU) hardware (TPUv4p, TPUv5p and TPUv5e). Training vision-language models (VLMs) requires significant computational power. TPUs, designed specifically for matrix operations common in machine learning, offer several advantages in this domain:

- Performance: TPUs are specifically designed to handle the massive computations involved in training VLMs. They can speed up training considerably compared to CPUs.
- Memory: TPUs often come with large amounts of high-bandwidth memory, allowing for the handling of large models and batch sizes during training. This can lead to better model quality.
- Scalability: TPU Pods (large clusters of TPUs) provide a scalable solution for handling the growing complexity of large foundation models. You can distribute training across multiple TPU devices for faster and more efficient processing.
- Cost-effectiveness: In many scenarios, TPUs can provide a more cost-effective solution for
… (4,926 more characters)
```

Answer:

```text
* To activate the model's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used, specifically setting a system instruction with the `developer` role.
* The model requires a JSON schema definition for the functions and a user query as input.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

Result:

```text
* To activate the model's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used, specifically setting a system instruction with the `developer` role.
* The model requires a JSON schema definition for the functions and a user query as input.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 123. `summarize[11].one.parts[2].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:28, ended 2026-12-28 23:41:29

Inputs:

```json
{
  "first_chunk": 848,
  "last_chunk": 853
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:29 | `knowledge_fetch_chunks` | {"first_chunk": 848, "last_chunk": 853} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 848-853 (6) === ## FunctionGemma model card > Usage and Limitations > Intended Usage ### Intended Usage This model is not intended for use as a direct dialogue model. Open Large Language Models (LLMs) have a wide range of applications across various industries and domains. The following list of potential uses is not comprehensive. The purpose of this list is to provide contextu… |

Result:

```text
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 848-853 (6) ===


## FunctionGemma model card > Usage and Limitations > Intended Usage

### Intended Usage

This model is not intended for use as a direct dialogue model.

Open Large Language Models (LLMs) have a wide range of applications across
various industries and domains. The following list of potential uses is not
comprehensive. The purpose of this list is to provide contextual information
about the possible use-cases that the model creators considered as part of model
training and development.

- Content Creation and Communication- Text Generation: These models can be used to generate creative text formats such as poems, scripts, code, marketing copy, and email drafts.
- Chatbots and Conversational AI: Power conversational interfaces for customer service, virtual assistants, or interactive applications.
- Text Summarization: Generate concise summaries of a text corpus, research papers, or reports.
 
- Research and Education- Natural Language Processing (NLP) Research: These models can serve as a foundation for researchers to experiment with NLP techniques, develop algorithms, and contribute to the advancement of the field.
- Language Learning Tools: Support interactive language learning experiences, aiding in grammar correction or providing writing practice.
- Knowledge Exploration: Assist researchers in exploring large bodies of text by generating summaries or answering questions about specific topics.


## FunctionGemma model card > Usage and Limitations > Limitations

### Limitations

- Training Data- The quality and diversity of the training data significantly influence the model's capabilities. Biases or gaps in the training data can lead to limitations in the model's responses.
- The scope of the training dataset determines the subject areas the model can handle effectively.
 
- Context and Task Complexity- Models are better at tasks that can be framed with clear prompts and instructions. Open-ended or highly complex tasks might be challenging.
- A model's performance can be influenced by the amount of context provided (longer context generally leads to better outputs, up to a certain point).
 
- Language Ambiguity and Nuance- Natural language is inherently complex. Models might struggle to grasp subtle nuances, sarcasm, or figurative language.
 
- Factual Accuracy- Models generate responses based on information they learned from their training datasets, but they are not knowledge bases. They may generate incorrect or outdated factual statements.
 
- Common Sense- Models rely on statistical patterns in language. They might lack the ability to apply common sense reasoning in certain situations.


## FunctionGemma model card > Usage and Limitations > Ethical Considerations and Risks

### Ethical Considerations and Risks

The development of large language models (LLMs) raises several ethical concerns. In creating an open model, we have carefully considered the fol
… (2,177 more characters)
```

### 124. `summarize[11].one.parts[2].summary` · agent · completed · 1.2 s

- Started 2026-12-28 23:41:29, ended 2026-12-28 23:41:30

Inputs:

```json
{
  "document": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "section": "FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 848-853 (6) ===\n\n\n## FunctionGemma model card > Usage and Limitations > Intended Usage\n\n### Intended Usage\n\nThis model is not intended for use as a direct dialogue model.\n\nOpen Large Language Models (LLMs) have a wide range of applications across\nvarious industries and domains. The following list of potential uses is not\ncomprehensive. The purpose of this list is to provide contextual information\nabout the possible use-cases that the model creators considered as part of model\ntraining and development.\n\n- Content Creation and Communication- Text Generation: These models can be used to generate creative text formats such as poems, scripts, code, marketing copy, and email drafts.\n- Chatbots and Conversational AI: Power conversational interfaces for customer service, virtual assistants, or interactive applications.\n- Text Summarization: Generate concise summaries of a text corpus, research papers, or reports.\n \n- Research and Education- Natural Language Processing (NLP) Research: These models can serve as a foundation for researchers to experiment with NLP techniques, develop algorithms, and contribute to the advancement of the field.\n- Language Learning Tools: Support interactive language learning experiences, aiding in grammar correction or providing writing practice.\n- Knowledge Exploration: Assist researchers in exploring large bodies of text by generating summaries or answering questions about specific topics.\n\n\n## FunctionGemma model card > Usage and Limitations > Limitations\n\n### Limitations\n\n- Training Data- The quality and diversity of the training data significantly influence the model's capabilities. Biases or gaps in the training data can lead to limitations in the model's responses.\n- The scope of the training dataset determines the subject areas the model can handle effectively.\n \n- Context and Task Complexity- Models are better at tasks that can be framed with clear prompts and instructions. Open-ended or highly complex tasks might be challenging.\n- A model's performance can be influenced by the amount of context provided (longer context generally leads to better outputs, up to a certain point).\n \n- Language Ambiguity and Nuance- Natural language is inherently complex. Models might struggle to grasp subtle nuances, sarcasm, or figurative language.\n \n- Factual Accuracy- Models generate responses based on information they learned from their training datasets, but they are not knowledge bases. They may generate incorrect or outdated factual statements.\n \n- Comm
… (2,626 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,446 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_11/parts_2`
- Speed: prefill 1,413 tokens/s (1.0 s), generation 77.1 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md** (FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/google-functiongemma-270m-it · Hugging Face.md: chunks 848-853 (6) ===


## FunctionGemma model card > Usage and Limitations > Intended Usage

### Intended Usage

This model is not intended for use as a direct dialogue model.

Open Large Language Models (LLMs) have a wide range of applications across
various industries and domains. The following list of potential uses is not
comprehensive. The purpose of this list is to provide contextual information
about the possible use-cases that the model creators considered as part of model
training and development.

- Content Creation and Communication- Text Generation: These models can be used to generate creative text formats such as poems, scripts, code, marketing copy, and email drafts.
- Chatbots and Conversational AI: Power conversational interfaces for customer service, virtual assistants, or interactive applications.
- Text Summarization: Generate concise summaries of a text corpus, research papers, or reports.
 
- Research and Education- Natural Language Processing (NLP) Research: These models can serve as a foundation for researchers to experiment with NLP techniques, develop algorithms, and contribute to the advancement of the field.
- Language Learning Tools: Support interactive language learning experiences, aiding in grammar correction or providing writing practice.
- Knowledge Exploration: Assist researchers in exploring large bodies of text by generating summaries or answering questions about specific topics.


## FunctionGemma model card > Usage and Limitations > Limitations

### Limitations

- Training Data- The quality and diversity of the training data significantly influence the model's capabilities. Biases or gaps in the training data can lead to limitations in the model's responses.
- The scope of the training dataset determines the subject areas the model can handle effectively.
 
- Context and Task Complexity- Models are better at tasks that can be framed with clear prompts and instructions. Open-ended or highly complex tasks might be challenging.
- A model's performance can be influenced by the amount of context provided (longer context generally leads to better outputs, up to a certain point).
 
- Language Ambiguity and Nuance- Natural language is inherently complex. Models might struggle to grasp subtle nuances, sarcasm, or figurative language.
 
- Factual Accuracy- Models generate responses based on information they learned from their training datasets, but they are not knowledge bases. They may generate incorrect or outdated factual statements.
 
- Common Sense- Models rely on statistical patterns in language. They might lack the ability to apply common sense reasoning in certain situations.


## FunctionGemma model card > Usage and Limitations > Ethical Considerations and Risks

### Ethical Considerations and Risks

The development of large language models (LLMs) raises several ethical concerns. In creating an open model, we have carefully considered the following:

- Bias and Fairness- LLMs trained on large-scale, real-world text data can reflect socio-cultural biases embedded in the training material. These models underwent careful scrutiny, input data pre-processing described and posterior evaluations reported in this card.
 
- Misinformation and Misuse- LLMs can be misused to generate text that is false, misleading, or harmful.
- Guidelines are provided for responsible use with the model, see the Responsible Generative AI Toolkit.
 
- Transparency and Accountability:- This model card summarizes details on the models' architecture, capabilities, limitations, and evaluation processes.
- A responsibly developed open model offers the opportunity to share innovation by making LLM technology accessible to developers and researchers across the AI ecosystem.

Risks identified and mitigations:

- Perpetuation of biases: It's encouraged to perform continuous monitoring (using evaluation metrics, human review) and the exploration of de-biasing techniques during model training, fine-tuning, and other use cases.
- Generation of harmful content: Mechanisms and guidelines for content safety are essential. Developers are encouraged to exercise caution and implement appropriate content safety safeguards based on their specific product policies and application use cases.
- Misuse for malicious purposes: Technical limitations and developer and end-user education can help mitigate against malicious applications of LLMs. Educational resources and reporting mechanisms for users to flag misuse are provided. Prohibited uses of Gemma models are outlined in the Gemma Prohibited Use Policy..
- Privacy violations: Models were trained on data filtered for removal of PII (Personally Identifiable Information). Developers are encouraged to adhere to privacy regulations with privacy-preserving techniques.


## FunctionGemma model card > Usage and Limitations > Benefits

### Benefits

At the time of release, this family of models provides high-performance open large language
… (167 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 125. `summarize[11].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:30, ended 2026-12-28 23:41:30

Inputs:

```json
{
  "windows": [
    {
      "title": "google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)",
      "headers": [
        "google/functiongemma-270m-it · Hugging Face",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Run batch inference",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
        "google/functiongemma-270m-it · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
        "google/functiongemma-270m-it · Hugging Face > Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
        "google/functiongemma-270m-it · Hugging Face > Access Gemma on Hugging Face",
        "FunctionGemma model card",
        "FunctionGemma model card > Model Information",
        "FunctionGemma model card > Model Information > Description",
        "FunctionGemma model card > Model Information > Inputs and outputs"
      ],
      "first_chunk": 814,
      "last_chunk": 830,
      "chunk_count": 17
    },
    {
      "title": "FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)",
      "headers": [
        "FunctionGemma model card > Model Information > Basic Usage",
        "FunctionGemma model card > Model Data",
        "FunctionGemma model card > Model Data > Training Dataset",
        "FunctionGemma model card > Model Data > Data Preprocessing",
        "FunctionGemma model card > Implementation Information",
        "FunctionGemma model card > Implementation Information > Hardware",
        "FunctionGemma model card > Implementation Information > Software",
        "FunctionGemma model card > Evaluation",
        "FunctionGemma model card > Evaluation > Benchmark Results",
        "FunctionGemma model card > Ethics and Safety",
        "FunctionGemma model card > Ethics and Safety > Evaluation Approach",
        "FunctionGemma model card > Ethics and Safety > Evaluation Results",
        "FunctionGemma model card > Usage and Limitations"
      ],
      "first_chunk": 831,
      "last_chunk": 847,
      "chunk_count": 17
    },
    {
      "title": "FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)",
      "headers": [
        "FunctionGemma model card > Usage and Limitations > Intended Usage",
        "FunctionGemma model card > Usage and Limitations > Limitations",
        "FunctionGemma model card > Usage and Limitations > Ethical Considerations and Risks",
        "FunctionGemma model card > Usage and Limitations 
… (528 more characters)
```

Result:

```text
## google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)

Nothing on the focus.

## FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)

* To activate the model's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used, specifically setting a system instruction with the `developer` role.
* The model requires a JSON schema definition for the functions and a user query as input.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.

## FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)

Nothing on the focus.
```

### 126. `summarize[11].one.overview` · agent · completed · 2.9 s

- Started 2026-12-28 23:41:30, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "document": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)\n\nNothing on the focus.\n\n## FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)\n\n* To activate the model's function calling logic, an \"ESSENTIAL SYSTEM PROMPT\" must be used, specifically setting a system instruction with the `developer` role.\n* The model requires a JSON schema definition for the functions and a user query as input.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.\n\n## FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 670 tokens in, 218 out, session `flow-synthesize_documents-0a1cdd73/summarize_11`
- Speed: prefill 1,448 tokens/s (0.5 s), generation 92.2 tokens/s (2.4 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)

Nothing on the focus.

## FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)

* To activate the model's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used, specifically setting a system instruction with the `developer` role.
* The model requires a JSON schema definition for the functions and a user query as input.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.

## FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short:
The document states that to activate FunctionGemma's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used by setting a system instruction with the `developer` role. The model requires a JSON schema definition for the functions and a user query as input. The document says nothing regarding the rules for tool calling prompts for local models in general, nor does it mention how Qwen, Gemma, and Mistral differ.

## Key points:
* An "ESSENTIAL SYSTEM PROMPT" must be used to activate the model's function calling logic, specifically setting a system instruction with the `developer` role [FunctionGemma model card > Model Information > Basic Usage].
* The model requires a JSON schema definition for the functions and a user query as input [FunctionGemma model card > Model Information > Basic Usage].

## Open questions or gaps:
The document does not provide information on the general rules for tool calling prompts for local models, nor does it address the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short:
The document states that to activate FunctionGemma's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used by setting a system instruction with the `developer` role. The model requires a JSON schema definition for the functions and a user query as input. The document says nothing regarding the rules for tool calling prompts for local models in general, nor does it mention how Qwen, Gemma, and Mistral differ.

## Key points:
* An "ESSENTIAL SYSTEM PROMPT" must be used to activate the model's function calling logic, specifically setting a system instruction with the `developer` role [FunctionGemma model card > Model Information > Basic Usage].
* The model requires a JSON schema definition for the functions and a user query as input [FunctionGemma model card > Model Information > Basic Usage].

## Open questions or gaps:
The document does not provide information on the general rules for tool calling prompts for local models, nor does it address the differences between Qwen, Gemma, and Mistral.
```

### 127. `summarize[11].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "document": "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "overview": "## In short:\nThe document states that to activate FunctionGemma's function calling logic, an \"ESSENTIAL SYSTEM PROMPT\" must be used by setting a system instruction with the `developer` role. The model requires a JSON schema definition for the functions and a user query as input. The document says nothing regarding the rules for tool calling prompts for local models in general, nor does it mention how Qwen, Gemma, and Mistral differ.\n\n## Key points:\n* An \"ESSENTIAL SYSTEM PROMPT\" must be used to activate the model's function calling logic, specifically setting a system instruction with the `developer` role [FunctionGemma model card > Model Information > Basic Usage].\n* The model requires a JSON schema definition for the functions and a user query as input [FunctionGemma model card > Model Information > Basic Usage].\n\n## Open questions or gaps:\nThe document does not provide information on the general rules for tool calling prompts for local models, nor does it address the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## google/functiongemma-270m-it · Hugging Face … FunctionGemma model card > Model Information > Inputs and outputs (12 sections)\n\nNothing on the focus.\n\n## FunctionGemma model card > Model Information > Basic Usage … FunctionGemma model card > Usage and Limitations (13 sections)\n\n* To activate the model's function calling logic, an \"ESSENTIAL SYSTEM PROMPT\" must be used, specifically setting a system instruction with the `developer` role.\n* The model requires a JSON schema definition for the functions and a user query as input.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.\n\n## FunctionGemma model card > Usage and Limitations > Intended Usage … FunctionGemma model card > Usage and Limitations > Benefits (4 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md

## In short:
The document states that to activate FunctionGemma's function calling logic, an "ESSENTIAL SYSTEM PROMPT" must be used by setting a system instruction with the `developer` role. The model requires a JSON schema definition for the functions and a user query as input. The document says nothing regarding the rules for tool calling prompts for local models in general, nor does it mention how Qwen, Gemma, and Mistral differ.

## Key points:
* An "ESSENTIAL SYSTEM PROMPT" must be used to activate the model's function calling logic, specifically setting a system instruction with the `developer` role [FunctionGemma model card > Model Information > Basic Usage].
* The model requires a JSON schema definition for the functions and a user query as input [FunctionGemma model card > Model Information > Basic Usage].

## Open questions or gaps:
The document does not provide information on the general rules for tool calling prompts for local models, nor does it address the differences between Qwen, Gemma, and Mistral.
```

### 128. `summarize[12].one` · flow · completed · 4.4 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "file": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md

## In short
The document covers the topic of Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client. The provided text says nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 129. `summarize[12].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:33 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md", "max_c… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md", "total_chunks": 16, "sections": [ { "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client", "first_chunk": 974, "last_chunk": 975, "chunk_count": 2 }, { "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it", "first_chunk": 976, "last_chunk": 978, "chunk_count": 3 }, { "header": "Guarant… |

Result:

```json
{
  "file_path": "local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "total_chunks": 16,
  "sections": [
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
      "first_chunk": 974,
      "last_chunk": 975,
      "chunk_count": 2
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it",
      "first_chunk": 976,
      "last_chunk": 978,
      "chunk_count": 3
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > What the schema fixes, and what it does not",
      "first_chunk": 979,
      "last_chunk": 979,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > On the GPU",
      "first_chunk": 980,
      "last_chunk": 980,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Without Pydantic",
      "first_chunk": 981,
      "last_chunk": 982,
      "chunk_count": 2
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > How it works",
      "first_chunk": 983,
      "last_chunk": 983,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Can I use OpenAI structured outputs with a local model?",
      "first_chunk": 984,
      "last_chunk": 984,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does a 0.5B model really produce valid JSON?",
      "first_chunk": 985,
      "last_chunk": 985,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Which local model is best for extracting structured data?",
      "first_chunk": 986,
      "last_chunk": 986,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does it need a GPU or an API key?",
      "first_chunk": 987,
      "last_chunk": 987,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Getting it",
      "first_chunk": 988,
      "last_chunk": 988,
      "chunk_count": 1
    },
    {
      "header": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related",
      "first_chunk": 989,
      "last_chunk": 989,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)",
      "headers": [
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it",
        "Gu
… (1,224 more characters)
```

### 130. `summarize[12].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "windows": [
    {
      "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)",
      "headers": [
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > What the schema fixes, and what it does not",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > On the GPU",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Without Pydantic",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > How it works",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Can I use OpenAI structured outputs with a local model?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does a 0.5B model really produce valid JSON?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Which local model is best for extracting structured data?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does it need a GPU or an API key?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Getting it",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related"
      ],
      "first_chunk": 974,
      "last_chunk": 989,
      "chunk_count": 16
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)",
    "headers": [
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > What the schema fixes, and what it does not",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > On the GPU",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Without Pydantic",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > How it works",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Can I use OpenAI structured outputs with a local model?",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does a 0.5B model really produce valid JSON?",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Which local model is best for extracting structured data?",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does it need a GPU or an API key?",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Getting it",
      "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related"
    ],
    "first_chunk": 974,
    "last_chunk": 989,
    "chunk_count": 16
  }
]
```

### 131. `summarize[12].one.parts` · loop · completed · 2.5 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:35

### 132. `summarize[12].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:33

Inputs:

```json
{
  "first_chunk": 974,
  "last_chunk": 989
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:33 | `knowledge_fetch_chunks` | {"first_chunk": 974, "last_chunk": 989} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md: chunks 974-989 (16) === ## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client # Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client Source: https://kjarni.ai/blog/structured-output-local-llm-pydantic/, retrieved 2026-12-27 Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pyd… |

Result:

```text
=== local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md: chunks 974-989 (16) ===


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

Source: https://kjarni.ai/blog/structured-output-local-llm-pydantic/, retrieved 2026-12-27

Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.

completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[{"role": "user", "content": email}],
    response_format=Order,
)
print(completion.choices[0].message.parsed)


customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'


That is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a
1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The
server masks the model's choices at every token, so the reply is always JSON that fits the
class: it cannot add a code fence, skip a field or put text where a number goes.

Small models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it

## Try it

You need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:

curl -fsSL https://kjarni.ai/install.sh | sh


On Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal
so `kjarni` is on your PATH, then start it and leave it running:

kjarni serve


It listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:

mkdir extract && cd extract
python3 -m venv .venv && source .venv/bin/activate
pip install openai


Save this as `extract.py`:

from typing import Literal
from openai import OpenAI
from pydantic import BaseModel
client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="local")
class Order(BaseModel):
    customer: str
    product: str
    quantity: int
    urgent: bool
    sentiment: Literal["positive", "neutral", "negative"]
email = """Hi, this is Maria Lopez. I need 12 more of the blue ceramic mugs
before Friday, our cafe opens Saturday and we're short. Last batch was lovely!"""
completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[
        {"role": "system", "content": "Extract the order from the email."},
        {"role": "user", "content": email},
    ],
    response_format=Order,
)
order = completion.choices[0].message.parsed
print(order)
print(order.quantity * 2)


python extract.py


customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
24


`order` is a real `Order`: `
… (6,355 more characters)
```

### 133. `summarize[12].one.parts[0].summary` · agent · completed · 2.5 s

- Started 2026-12-28 23:41:33, ended 2026-12-28 23:41:35

Inputs:

```json
{
  "document": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "section": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md: chunks 974-989 (16) ===\n\n\n## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client\n\n# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client\n\nSource: https://kjarni.ai/blog/structured-output-local-llm-pydantic/, retrieved 2026-12-27\n\nStructured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.\n\ncompletion = client.chat.completions.parse(\n    model=\"qwen2.5-1.5b-instruct\",\n    messages=[{\"role\": \"user\", \"content\": email}],\n    response_format=Order,\n)\nprint(completion.choices[0].message.parsed)\n\n\ncustomer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'\n\n\nThat is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a\n1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The\nserver masks the model's choices at every token, so the reply is always JSON that fits the\nclass: it cannot add a code fence, skip a field or put text where a number goes.\n\nSmall models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.\n\n\n## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it\n\n## Try it\n\nYou need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:\n\ncurl -fsSL https://kjarni.ai/install.sh | sh\n\n\nOn Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal\nso `kjarni` is on your PATH, then start it and leave it running:\n\nkjarni serve\n\n\nIt listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:\n\nmkdir extract && cd extract\npython3 -m venv .venv && source .venv/bin/activate\npip install openai\n\n\nSave this as `extract.py`:\n\nfrom typing import Literal\nfrom openai import OpenAI\nfrom pydantic import BaseModel\nclient = OpenAI(base_url=\"http://127.0.0.1:8080/v1\", api_key=\"local\")\nclass Order(BaseModel):\n    customer: str\n    product: str\n    quantity: int\n    urgent: bool\n    sentiment: Literal[\"positive\", \"neutral\", \"negative\"]\nemail = \"\"\"Hi, this is Maria Lopez. I need 12 more of the blue ceramic mugs\nbefore Friday, our cafe opens Saturday and we're short. L
… (7,145 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,175 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_12/parts_0`
- Speed: prefill 1,351 tokens/s (2.4 s), generation 75.9 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md** (Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md: chunks 974-989 (16) ===


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

Source: https://kjarni.ai/blog/structured-output-local-llm-pydantic/, retrieved 2026-12-27

Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.

completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[{"role": "user", "content": email}],
    response_format=Order,
)
print(completion.choices[0].message.parsed)


customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'


That is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a
1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The
server masks the model's choices at every token, so the reply is always JSON that fits the
class: it cannot add a code fence, skip a field or put text where a number goes.

Small models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it

## Try it

You need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:

curl -fsSL https://kjarni.ai/install.sh | sh


On Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal
so `kjarni` is on your PATH, then start it and leave it running:

kjarni serve


It listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:

mkdir extract && cd extract
python3 -m venv .venv && source .venv/bin/activate
pip install openai


Save this as `extract.py`:

from typing import Literal
from openai import OpenAI
from pydantic import BaseModel
client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="local")
class Order(BaseModel):
    customer: str
    product: str
    quantity: int
    urgent: bool
    sentiment: Literal["positive", "neutral", "negative"]
email = """Hi, this is Maria Lopez. I need 12 more of the blue ceramic mugs
before Friday, our cafe opens Saturday and we're short. Last batch was lovely!"""
completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[
        {"role": "system", "content": "Extract the order from the email."},
        {"role": "user", "content": email},
    ],
    response_format=Order,
)
order = completion.choices[0].message.parsed
print(order)
print(order.quantity * 2)


python extract.py


customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
24


`order` is a real `Order`: `quantity` is an `int` you can do arithmetic with, and
`sentiment` is one of the three strings and nothing else. The first request downloads the
model (3.1 GB) and loads it. After that it needs no network.

`openai` brings Pydantic with it. The API key is not checked unless you set one with
`kjarni serve --api-key`.


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > What the schema fixes, and what it does not

## What the schema fixes, and what it does not

The same email, ten times each, through the same server. "Without" asks in the system
prompt for only a JSON object with those keys and the allowed values, then validates with
`Order.model_validate_json`. "With" is the `parse()` call above.

| Without the schema | Without, code fence stripped | With the schema | |
|---|---|---|---|
| qwen2.5-0.5b-instruct: valid `Order` | 0 of 10 | 8 of 10 | 10 of 10 | 
| qwen2.5-1.5b-instruct: valid `Order` | 10 of 10 | 10 of 10 |

Stripping the fence by hand gets the 0.5B most of the way. Its two failures put the number
`12` in `product`, which no amount of string cleaning fixes.

The schema guarantees the shape, not the facts. With it, the 0.5B gave a valid `Order` every
time, but called this happy customer's sentiment `"negative"` in 4 of 10 runs. The 1.5B got
every field right in all 10. Use the 0.5B where the fields are copied from the text, such as
names, numbers and dates, and the 1.5B or larger where the model has to judge.


## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > On the GPU

## On the GPU

kjarni serve --gpu


Vulkan on Linux and Windows, Metal on macOS, DirectX 12 on Windows; no CUDA. Seconds per extraction, the average of ten, on an Intel Core i7-13700 and the desktop's GPU:

| CPU | GPU | |
|---|---|---|
| qwen2.5-0.5b-instruct | 3.0 s | 0.7 s | 
| qwen2.5-1.5b-instruct | 10.1 s | 1.2 s |

On a CPU alone, the 0.5B is the practical choice for a batch; with any GPU, the 1.5B is fast enough 
… (4,393 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 134. `summarize[12].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:35, ended 2026-12-28 23:41:35

Inputs:

```json
{
  "windows": [
    {
      "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)",
      "headers": [
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Try it",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > What the schema fixes, and what it does not",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > On the GPU",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Without Pydantic",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > How it works",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Can I use OpenAI structured outputs with a local model?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does a 0.5B model really produce valid JSON?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Which local model is best for extracting structured data?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > FAQ > Does it need a GPU or an API key?",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Getting it",
        "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related"
      ],
      "first_chunk": 974,
      "last_chunk": 989,
      "chunk_count": 16
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)

Nothing on the focus.
```

### 135. `summarize[12].one.overview` · agent · completed · 1.7 s

- Started 2026-12-28 23:41:35, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "document": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 536 tokens in, 119 out, session `flow-synthesize_documents-0a1cdd73/summarize_12`
- Speed: prefill 1,688 tokens/s (0.3 s), generation 89.7 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document covers the topic of Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client. The provided text says nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

Result:

```text
## In short
The document covers the topic of Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client. The provided text says nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 136. `summarize[12].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "document": "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "overview": "## In short\nThe document covers the topic of Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client. The provided text says nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n* Nothing on the focus. [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client]\n\n## Open questions or gaps\nThe document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.",
  "with_parts": false,
  "parts": "## Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client … Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client > Related (12 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md

## In short
The document covers the topic of Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client. The provided text says nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* Nothing on the focus. [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 137. `summarize[13].one` · flow · completed · 6.0 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "file": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md

## In short:
The document contains nothing on the focus. It does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)]
* Nothing on the focus. [Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog]

## Open questions or gaps:
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 138. `summarize[13].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:37 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md", "max_chunks": 1… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md", "total_chunks": 20, "sections": [ { "header": "Qwen Function Calling in Python: Examples \| OceanToken Blog", "first_chunk": 990, "last_chunk": 990, "chunk_count": 1 }, { "header": "Qwen Function Calling in Python: Examples", "first_chunk": 991, "last_chunk": 991, "chunk_count": 1 }, { "header": "Qwen Function Calling in Python: Examples > What Alibaba doc… |

Result:

```json
{
  "file_path": "local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "total_chunks": 20,
  "sections": [
    {
      "header": "Qwen Function Calling in Python: Examples | OceanToken Blog",
      "first_chunk": 990,
      "last_chunk": 990,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples",
      "first_chunk": 991,
      "last_chunk": 991,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling",
      "first_chunk": 992,
      "last_chunk": 993,
      "chunk_count": 2
    },
    {
      "header": "Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python",
      "first_chunk": 994,
      "last_chunk": 996,
      "chunk_count": 3
    },
    {
      "header": "Qwen Function Calling in Python: Examples > Forcing a tool: why \"required\" fails quietly",
      "first_chunk": 997,
      "last_chunk": 998,
      "chunk_count": 2
    },
    {
      "header": "Qwen Function Calling in Python: Examples > Streaming tool calls without broken JSON",
      "first_chunk": 999,
      "last_chunk": 1000,
      "chunk_count": 2
    },
    {
      "header": "Qwen Function Calling in Python: Examples > What breaks in Qwen tool calling",
      "first_chunk": 1001,
      "last_chunk": 1002,
      "chunk_count": 2
    },
    {
      "header": "Qwen Function Calling in Python: Examples > How to test this on your workload",
      "first_chunk": 1003,
      "last_chunk": 1003,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples > Running it on OceanToken",
      "first_chunk": 1004,
      "last_chunk": 1004,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples > FAQ",
      "first_chunk": 1005,
      "last_chunk": 1005,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples > Sources",
      "first_chunk": 1006,
      "last_chunk": 1006,
      "chunk_count": 1
    },
    {
      "header": "Qwen Function Calling in Python: Examples > Get your OceanToken API key",
      "first_chunk": 1007,
      "last_chunk": 1008,
      "chunk_count": 2
    },
    {
      "header": "Qwen Function Calling in Python: Examples > More from the blog",
      "first_chunk": 1009,
      "last_chunk": 1009,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)",
      "headers": [
        "Qwen Function Calling in Python: Examples | OceanToken Blog",
        "Qwen Function Calling in Python: Examples",
        "Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling",
        "Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python",
        "Qwen Function Calling in Pyt
… (1,063 more characters)
```

### 139. `summarize[13].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)",
      "headers": [
        "Qwen Function Calling in Python: Examples | OceanToken Blog",
        "Qwen Function Calling in Python: Examples",
        "Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling",
        "Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python",
        "Qwen Function Calling in Python: Examples > Forcing a tool: why \"required\" fails quietly",
        "Qwen Function Calling in Python: Examples > Streaming tool calls without broken JSON",
        "Qwen Function Calling in Python: Examples > What breaks in Qwen tool calling",
        "Qwen Function Calling in Python: Examples > How to test this on your workload",
        "Qwen Function Calling in Python: Examples > Running it on OceanToken",
        "Qwen Function Calling in Python: Examples > FAQ",
        "Qwen Function Calling in Python: Examples > Sources"
      ],
      "first_chunk": 990,
      "last_chunk": 1006,
      "chunk_count": 17
    },
    {
      "title": "Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog",
      "headers": [
        "Qwen Function Calling in Python: Examples > Get your OceanToken API key",
        "Qwen Function Calling in Python: Examples > More from the blog"
      ],
      "first_chunk": 1007,
      "last_chunk": 1009,
      "chunk_count": 3
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)",
    "headers": [
      "Qwen Function Calling in Python: Examples | OceanToken Blog",
      "Qwen Function Calling in Python: Examples",
      "Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling",
      "Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python",
      "Qwen Function Calling in Python: Examples > Forcing a tool: why \"required\" fails quietly",
      "Qwen Function Calling in Python: Examples > Streaming tool calls without broken JSON",
      "Qwen Function Calling in Python: Examples > What breaks in Qwen tool calling",
      "Qwen Function Calling in Python: Examples > How to test this on your workload",
      "Qwen Function Calling in Python: Examples > Running it on OceanToken",
      "Qwen Function Calling in Python: Examples > FAQ",
      "Qwen Function Calling in Python: Examples > Sources"
    ],
    "first_chunk": 990,
    "last_chunk": 1006,
    "chunk_count": 17
  },
  {
    "title": "Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog",
    "headers": [
      "Qwen Function Calling in Python: Examples > Get your OceanToken API key",
      "Qwen Function Calling in Python: Examples > More from the blog"
    ],
    "first_chunk": 1007,
    "last_chunk": 1009,
    "chunk_count": 3
  }
]
```

### 140. `summarize[13].one.parts` · loop · completed · 3.8 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:41

### 141. `summarize[13].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:37

Inputs:

```json
{
  "first_chunk": 990,
  "last_chunk": 1006
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:37 | `knowledge_fetch_chunks` | {"first_chunk": 990, "last_chunk": 1006} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 990-1006 (17) === ## Qwen Function Calling in Python: Examples \| OceanToken Blog # Qwen Function Calling in Python: Examples \| OceanToken Blog Source: https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python, retrieved 2026-12-27 ## Qwen Function Calling in Python: Examples # Qwen Function Calling in Python: Examples Qwen function calling i… |

Result:

```text
=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 990-1006 (17) ===


## Qwen Function Calling in Python: Examples | OceanToken Blog

# Qwen Function Calling in Python: Examples | OceanToken Blog

Source: https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python, retrieved 2026-12-27


## Qwen Function Calling in Python: Examples

# Qwen Function Calling in Python: Examples

Qwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.

By OceanToken Team

Editor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model "can't do tools" and pay for a bigger one.

**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: "tool"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice="required"`: Alibaba says Qwen models don't support it.


## Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling

## What Alibaba documents for Qwen tool calling

Each tool is `{"type": "function", "function": {"name", "description", "parameters"}}`, with `parameters` written as JSON Schema. Alibaba's Model Studio function calling guide  lists the controls, and one of them behaves differently from what OpenAI users expect.

| Setting | Behavior on Qwen | 
|---|---|
| `tool_choice="auto"` | Default; the model decides whether to call a tool | 
| `tool_choice={"type": "function", "function": {"name": "x"}}` | Forces one named tool | 
| `tool_choice="none"` | No tool calls | 
| `tool_choice="required"` | Not supported on Qwen models | 
| `parallel_tool_calls` | Defaults to `true`;`false`returns one call at a time |

Two practices from the same page show up directly in code. First, say in the system message when each tool should be used; Alibaba notes this usually improves tool-calling accuracy. Second, remove `tool_choice` on the request where the model summarizes tool output. If you leave a forcing value in place, the API may keep returning tool calls instead of an answer, and your loop never ends.


## Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python

## A complete Qwen function calling loop in Python

This script answers "where are my orders?" with a fake lookup. Swap in your own function and the structure stays the same.

import json, os
from openai import OpenAI
client = OpenAI(base_url="https://api.oceantoken.ai/v1",
                api_key=os.environ["OCEANTOKEN_API_KEY"])
MODEL = "qwen/qwen3.8-max-0902"
def 
… (8,957 more characters)
```

### 142. `summarize[13].one.parts[0].summary` · agent · completed · 2.7 s

- Started 2026-12-28 23:41:37, ended 2026-12-28 23:41:40

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "section": "Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 990-1006 (17) ===\n\n\n## Qwen Function Calling in Python: Examples | OceanToken Blog\n\n# Qwen Function Calling in Python: Examples | OceanToken Blog\n\nSource: https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python, retrieved 2026-12-27\n\n\n## Qwen Function Calling in Python: Examples\n\n# Qwen Function Calling in Python: Examples\n\nQwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.\n\nBy OceanToken Team\n\nEditor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model \"can't do tools\" and pay for a bigger one.\n\n**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: \"tool\"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice=\"required\"`: Alibaba says Qwen models don't support it.\n\n\n## Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling\n\n## What Alibaba documents for Qwen tool calling\n\nEach tool is `{\"type\": \"function\", \"function\": {\"name\", \"description\", \"parameters\"}}`, with `parameters` written as JSON Schema. Alibaba's Model Studio function calling guide  lists the controls, and one of them behaves differently from what OpenAI users expect.\n\n| Setting | Behavior on Qwen | \n|---|---|\n| `tool_choice=\"auto\"` | Default; the model decides whether to call a tool | \n| `tool_choice={\"type\": \"function\", \"function\": {\"name\": \"x\"}}` | Forces one named tool | \n| `tool_choice=\"none\"` | No tool calls | \n| `tool_choice=\"required\"` | Not supported on Qwen models | \n| `parallel_tool_calls` | Defaults to `true`;`false`returns one call at a time |\n\nTwo practices from the same page show up directly in code. First, say in the system message when each tool should be used; Alibaba notes this usually improves tool-calling accuracy. Second, remove `tool_choice` on the request where the model summarizes tool output. If you leave a forcing value in place, the API may keep returning tool calls instead of an answer, and your loop never ends.\n\n\n## Qwen Func
… (9,686 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,546 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_13/parts_0`
- Speed: prefill 1,407 tokens/s (2.5 s), generation 75.8 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md** (Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 990-1006 (17) ===


## Qwen Function Calling in Python: Examples | OceanToken Blog

# Qwen Function Calling in Python: Examples | OceanToken Blog

Source: https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python, retrieved 2026-12-27


## Qwen Function Calling in Python: Examples

# Qwen Function Calling in Python: Examples

Qwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.

By OceanToken Team

Editor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model "can't do tools" and pay for a bigger one.

**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: "tool"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice="required"`: Alibaba says Qwen models don't support it.


## Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling

## What Alibaba documents for Qwen tool calling

Each tool is `{"type": "function", "function": {"name", "description", "parameters"}}`, with `parameters` written as JSON Schema. Alibaba's Model Studio function calling guide  lists the controls, and one of them behaves differently from what OpenAI users expect.

| Setting | Behavior on Qwen | 
|---|---|
| `tool_choice="auto"` | Default; the model decides whether to call a tool | 
| `tool_choice={"type": "function", "function": {"name": "x"}}` | Forces one named tool | 
| `tool_choice="none"` | No tool calls | 
| `tool_choice="required"` | Not supported on Qwen models | 
| `parallel_tool_calls` | Defaults to `true`;`false`returns one call at a time |

Two practices from the same page show up directly in code. First, say in the system message when each tool should be used; Alibaba notes this usually improves tool-calling accuracy. Second, remove `tool_choice` on the request where the model summarizes tool output. If you leave a forcing value in place, the API may keep returning tool calls instead of an answer, and your loop never ends.


## Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python

## A complete Qwen function calling loop in Python

This script answers "where are my orders?" with a fake lookup. Swap in your own function and the structure stays the same.

import json, os
from openai import OpenAI
client = OpenAI(base_url="https://api.oceantoken.ai/v1",
                api_key=os.environ["OCEANTOKEN_API_KEY"])
MODEL = "qwen/qwen3.8-max-0902"
def get_order_status(order_id: str) -> dict:
    db = {"A100": "shipped", "A101": "processing"}
    return {"order_id": order_id, "status": db.get(order_id, "not found")}
TOOLS = [{"type": "function", "function": {
    "name": "get_order_status",
    "description": "Use when the user gives an order ID such as A100. Returns its status.",
    "parameters": {"type": "object",
        "properties": {"order_id": {"type": "string", "description": "Order ID, e.g. A100"}},
        "required": ["order_id"]}}}]
REGISTRY = {"get_order_status": get_order_status}
messages = [
    {"role": "system", "content": "If the user mentions an order ID, call get_order_status."},
    {"role": "user", "content": "Where are orders A100 and A101?"},
]
for turn in range(4):                       # hard cap on model calls
    r = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    msg = r.choices[0].message
    messages.append(msg)
    if not msg.tool_calls:
        print(msg.content)
        break
    for call in msg.tool_calls:
        try:
            args = json.loads(call.function.arguments)
            result = REGISTRYcall.function.name

        except Exception as e:              # errors go back to the model as data
            result = {"error": str(e)}
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": json.dumps(result)})

A good run asks for both lookups in one response, because `parallel_tool_calls` is on by default, and the inner loop handles that by iterating every entry. Dependent steps, such as finding a customer and then their orders, take extra turns, which is why the cap exists. Notice that the summary call here sends no `tool_choice` at all, which is exactly what Alibaba recommends.


## Qwen Function Calling in Python: Examples > Forcing a tool: why "required" fails quietly

## Forcing a tool: why "required" fails quietly

If you come from OpenAI, `tool_choice="required"` is the obvious way to make sure a lookup happens. 
… (6,950 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 143. `summarize[13].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:40, ended 2026-12-28 23:41:40

Inputs:

```json
{
  "first_chunk": 1007,
  "last_chunk": 1009
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:40 | `knowledge_fetch_chunks` | {"first_chunk": 1007, "last_chunk": 1009} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 1007-1009 (3) === ## Qwen Function Calling in Python: Examples > Get your OceanToken API key ## Get your OceanToken API key **Step 1: create an account.** Sign up with Google, GitHub or an email address, as a person or an organization. New personal accounts can claim a $1 trial credit that works with every model and is valid for 14 days, with no card needed (som… |

Result:

```text
=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 1007-1009 (3) ===


## Qwen Function Calling in Python: Examples > Get your OceanToken API key

## Get your OceanToken API key

**Step 1: create an account.** Sign up with Google, GitHub or an email address, as a person or an organization. New personal accounts can claim a $1 trial credit that works with every model and is valid for 14 days, with no card needed (some email domains are excluded).

**Step 2: copy your key and the base URL.** Open **API Keys** in the console. A new account already has a key named `default`, shown in full only once, so copy it then. **Create key** makes another one with its own credit limit and expiry, which is how you keep a test script from spending more than you planned. The base URL, `https://api.oceantoken.ai/v1`, sits on the same page.

**Step 3: run the snippet.** Paste your key into the snippet below and run it. Check the current rate on /qwen-api.

curl https://api.oceantoken.ai/v1/chat/completions \
  -H "Authorization: Bearer $OCEANTOKEN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.8-max-0902", "messages": [{"role": "user", "content": "Where is order A100?"}], "tools": [{"type": "function", "function": {"name": "get_order_status", "description": "Use when the user gives an order ID.", "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}}]}'


**Step 4: check usage and balance.** **Activity** shows spend, requests and tokens for the last 7 or 30 days, with a daily spend chart, and **Logs** lists each request with its model and cost. Your balance sits in the top bar; **Credits** is where you add more, in any amount you choose. Purchased credits are valid for 12 months.


## Qwen Function Calling in Python: Examples > More from the blog

## More from the blog

- ### From a Sketch to a Working Web Page with GPT-6.3 Astra- GPT-6.3 Astra can read a drawing and write code. A café order card shows where that skill helps, what a sketch leaves out and how to check the result yourself. 
- ### Seedance 2.6 API: Make a 7-Second Teaser from One Shot- Edit a Seedance 2.6 dog clip into a seven-second teaser. Watch both cuts, plan a title card, price a new take and get cURL and Python examples for OceanToken. 
- ### Kimi K3 JSON Output: json_schema, Python and Fixes- Kimi K3 JSON output takes response_format json_schema, not json_object. Python request, validation, one retry, and fixes for invalid or cut-off JSON.
```

### 144. `summarize[13].one.parts[1].summary` · agent · completed · 1.1 s

- Started 2026-12-28 23:41:40, ended 2026-12-28 23:41:41

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "section": "Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 1007-1009 (3) ===\n\n\n## Qwen Function Calling in Python: Examples > Get your OceanToken API key\n\n## Get your OceanToken API key\n\n**Step 1: create an account.** Sign up with Google, GitHub or an email address, as a person or an organization. New personal accounts can claim a $1 trial credit that works with every model and is valid for 14 days, with no card needed (some email domains are excluded).\n\n**Step 2: copy your key and the base URL.** Open **API Keys** in the console. A new account already has a key named `default`, shown in full only once, so copy it then. **Create key** makes another one with its own credit limit and expiry, which is how you keep a test script from spending more than you planned. The base URL, `https://api.oceantoken.ai/v1`, sits on the same page.\n\n**Step 3: run the snippet.** Paste your key into the snippet below and run it. Check the current rate on /qwen-api.\n\ncurl https://api.oceantoken.ai/v1/chat/completions \\\n  -H \"Authorization: Bearer $OCEANTOKEN_API_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"model\": \"qwen/qwen3.8-max-0902\", \"messages\": [{\"role\": \"user\", \"content\": \"Where is order A100?\"}], \"tools\": [{\"type\": \"function\", \"function\": {\"name\": \"get_order_status\", \"description\": \"Use when the user gives an order ID.\", \"parameters\": {\"type\": \"object\", \"properties\": {\"order_id\": {\"type\": \"string\"}}, \"required\": [\"order_id\"]}}}]}'\n\n\n**Step 4: check usage and balance.** **Activity** shows spend, requests and tokens for the last 7 or 30 days, with a daily spend chart, and **Logs** lists each request with its model and cost. Your balance sits in the top bar; **Credits** is where you add more, in any amount you choose. Purchased credits are valid for 12 months.\n\n\n## Qwen Function Calling in Python: Examples > More from the blog\n\n## More from the blog\n\n- ### From a Sketch to a Working Web Page with GPT-6.3 Astra- GPT-6.3 Astra can read a drawing and write code. A café order card shows where that skill helps, what a sketch leaves out and how to check the result yourself. \n- ### Seedance 2.6 API: Make a 7-Second Teaser from One Shot- Edit a Seedance 2.6 dog clip into a seven-second teaser. Watch both cuts, plan a title card, price a new take and get cURL and Python examples for OceanToken. \n- ### Kimi K3 JSON Output: json_schema, Python and Fixes- Kimi K3 JSON output takes response_format json_schema, not json_object. Python request, validation, one retry, and fixes 
… (31 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,159 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_13/parts_1`
- Speed: prefill 1,257 tokens/s (0.9 s), generation 78.1 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md** (Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md: chunks 1007-1009 (3) ===


## Qwen Function Calling in Python: Examples > Get your OceanToken API key

## Get your OceanToken API key

**Step 1: create an account.** Sign up with Google, GitHub or an email address, as a person or an organization. New personal accounts can claim a $1 trial credit that works with every model and is valid for 14 days, with no card needed (some email domains are excluded).

**Step 2: copy your key and the base URL.** Open **API Keys** in the console. A new account already has a key named `default`, shown in full only once, so copy it then. **Create key** makes another one with its own credit limit and expiry, which is how you keep a test script from spending more than you planned. The base URL, `https://api.oceantoken.ai/v1`, sits on the same page.

**Step 3: run the snippet.** Paste your key into the snippet below and run it. Check the current rate on /qwen-api.

curl https://api.oceantoken.ai/v1/chat/completions \
  -H "Authorization: Bearer $OCEANTOKEN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.8-max-0902", "messages": [{"role": "user", "content": "Where is order A100?"}], "tools": [{"type": "function", "function": {"name": "get_order_status", "description": "Use when the user gives an order ID.", "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}}]}'


**Step 4: check usage and balance.** **Activity** shows spend, requests and tokens for the last 7 or 30 days, with a daily spend chart, and **Logs** lists each request with its model and cost. Your balance sits in the top bar; **Credits** is where you add more, in any amount you choose. Purchased credits are valid for 12 months.


## Qwen Function Calling in Python: Examples > More from the blog

## More from the blog

- ### From a Sketch to a Working Web Page with GPT-6.3 Astra- GPT-6.3 Astra can read a drawing and write code. A café order card shows where that skill helps, what a sketch leaves out and how to check the result yourself. 
- ### Seedance 2.6 API: Make a 7-Second Teaser from One Shot- Edit a Seedance 2.6 dog clip into a seven-second teaser. Watch both cuts, plan a title card, price a new take and get cURL and Python examples for OceanToken. 
- ### Kimi K3 JSON Output: json_schema, Python and Fixes- Kimi K3 JSON output takes response_format json_schema, not json_object. Python request, validation, one retry, and fixes for invalid or cut-off JSON.
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 145. `summarize[13].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:41, ended 2026-12-28 23:41:41

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)",
      "headers": [
        "Qwen Function Calling in Python: Examples | OceanToken Blog",
        "Qwen Function Calling in Python: Examples",
        "Qwen Function Calling in Python: Examples > What Alibaba documents for Qwen tool calling",
        "Qwen Function Calling in Python: Examples > A complete Qwen function calling loop in Python",
        "Qwen Function Calling in Python: Examples > Forcing a tool: why \"required\" fails quietly",
        "Qwen Function Calling in Python: Examples > Streaming tool calls without broken JSON",
        "Qwen Function Calling in Python: Examples > What breaks in Qwen tool calling",
        "Qwen Function Calling in Python: Examples > How to test this on your workload",
        "Qwen Function Calling in Python: Examples > Running it on OceanToken",
        "Qwen Function Calling in Python: Examples > FAQ",
        "Qwen Function Calling in Python: Examples > Sources"
      ],
      "first_chunk": 990,
      "last_chunk": 1006,
      "chunk_count": 17
    },
    {
      "title": "Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog",
      "headers": [
        "Qwen Function Calling in Python: Examples > Get your OceanToken API key",
        "Qwen Function Calling in Python: Examples > More from the blog"
      ],
      "first_chunk": 1007,
      "last_chunk": 1009,
      "chunk_count": 3
    }
  ],
  "summaries": [
    "Nothing on the focus.",
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)

Nothing on the focus.

## Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog

Nothing on the focus.
```

### 146. `summarize[13].one.overview` · agent · completed · 2.0 s

- Started 2026-12-28 23:41:41, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)\n\nNothing on the focus.\n\n## Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 559 tokens in, 154 out, session `flow-synthesize_documents-0a1cdd73/summarize_13`
- Speed: prefill 1,667 tokens/s (0.3 s), generation 94.4 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)

Nothing on the focus.

## Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short:
The document contains nothing on the focus. It does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)]
* Nothing on the focus. [Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog]

## Open questions or gaps:
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short:
The document contains nothing on the focus. It does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)]
* Nothing on the focus. [Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog]

## Open questions or gaps:
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 147. `summarize[13].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "overview": "## In short:\nThe document contains nothing on the focus. It does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points:\n* Nothing on the focus. [Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)]\n* Nothing on the focus. [Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog]\n\n## Open questions or gaps:\nThe document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)\n\nNothing on the focus.\n\n## Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md

## In short:
The document contains nothing on the focus. It does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen Function Calling in Python: Examples | OceanToken Blog … Qwen Function Calling in Python: Examples > Sources (11 sections)]
* Nothing on the focus. [Qwen Function Calling in Python: Examples > Get your OceanToken API key & Qwen Function Calling in Python: Examples > More from the blog]

## Open questions or gaps:
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 148. `summarize[14].one` · flow · completed · 4.8 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "file": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md

## Overview

The document provides performance benchmarks for Qwen3-Coder: How to Run Locally. It does not contain information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points

* Nothing on the focus. [Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)]

## Open questions or gaps

The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 149. `summarize[14].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:43 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md", "total_chunks": 14, "sections": [ { "header": "Qwen3-Coder: How to Run Locally \| Unsloth Documentation", "first_chunk": 1010, "last_chunk": 1010, "chunk_count": 1 }, { "header": "🌠Qwen3-Coder: How to Run Locally", "first_chunk": 1011, "last_chunk": 1011, "chunk_count": 1 }, { "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommende… |

Result:

```json
{
  "file_path": "local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "total_chunks": 14,
  "sections": [
    {
      "header": "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
      "first_chunk": 1010,
      "last_chunk": 1010,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally",
      "first_chunk": 1011,
      "last_chunk": 1011,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings",
      "first_chunk": 1012,
      "last_chunk": 1012,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:",
      "first_chunk": 1013,
      "last_chunk": 1013,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
      "first_chunk": 1014,
      "last_chunk": 1014,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
      "first_chunk": 1015,
      "last_chunk": 1015,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct:",
      "first_chunk": 1016,
      "last_chunk": 1016,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial",
      "first_chunk": 1017,
      "last_chunk": 1017,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 🛠️ Improving generation speed",
      "first_chunk": 1018,
      "last_chunk": 1019,
      "chunk_count": 2
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📐How to fit long context (256K to 1M)",
      "first_chunk": 1020,
      "last_chunk": 1020,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes",
      "first_chunk": 1021,
      "last_chunk": 1021,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes > Using Tool Calling",
      "first_chunk": 1022,
      "last_chunk": 1022,
      "chunk_count": 1
    },
    {
      "header": "🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks",
      "first_chunk": 1023,
      "last_chunk": 1023,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)",
      "headers": [
… (1,513 more characters)
```

### 150. `summarize[14].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)",
      "headers": [
        "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
        "🌠Qwen3-Coder: How to Run Locally",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct:",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 🛠️ Improving generation speed",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📐How to fit long context (256K to 1M)",
        "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes",
        "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes > Using Tool Calling",
        "🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks"
      ],
      "first_chunk": 1010,
      "last_chunk": 1023,
      "chunk_count": 14
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)",
    "headers": [
      "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
      "🌠Qwen3-Coder: How to Run Locally",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct:",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 🛠️ Improving generation speed",
      "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📐How to fit long context (256K to 1M)",
      "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes",
      "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes > Using Tool Calling",
      "🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks"
    ],
    "first_chunk": 1010,
    "last_chunk": 1023,
    "chunk_count": 14
  }
]
```

### 151. `summarize[14].one.parts` · loop · completed · 2.7 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:46

### 152. `summarize[14].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:43

Inputs:

```json
{
  "first_chunk": 1010,
  "last_chunk": 1023
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:43 | `knowledge_fetch_chunks` | {"first_chunk": 1010, "last_chunk": 1023} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md: chunks 1010-1023 (14) === ## Qwen3-Coder: How to Run Locally \| Unsloth Documentation # Qwen3-Coder: How to Run Locally \| Unsloth Documentation Source: https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally, retrieved 2026-12-27 ## 🌠Qwen3-Coder: How to Run Locally # 🌠Qwen3-Coder: How to Run Locally Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally wi… |

Result:

```text
=== local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md: chunks 1010-1023 (14) ===


## Qwen3-Coder: How to Run Locally | Unsloth Documentation

# Qwen3-Coder: How to Run Locally | Unsloth Documentation

Source: https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally, retrieved 2026-12-27


## 🌠Qwen3-Coder: How to Run Locally

# 🌠Qwen3-Coder: How to Run Locally

Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.

Qwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.

We also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.

**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings

### ⚙️ Recommended Settings

Qwen recommends these inference settings for both models:

`temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`

- **Temperature of 0.7**
- Top_K of 20 
- Min_P of 0.00 (optional, but 0.01 works well, llama.cpp default is 0.1) 
- Top_P of 0.8 
- **Repetition Penalty of 1.05**
- Chat template: 
- Recommended context output: 65,536 tokens (can be increased). Details here.

**Chat template/prompt format with newlines un-rendered**

**Chat template for tool calling** (Getting the current temperature for San Francisco). More details here for how to format tool calls.


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:

### Run Qwen3-Coder-30B-A3B-Instruct:

To achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.

Given that this is a non thinking model, there is no need to set `thinking=False` and the model does not generate `<think> </think>` blocks.


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

#### 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Install - `ollama`if you haven't already! You can only run models up to 32B in size.

- Run the model! Note you can call - `ollama serve`in another terminal if it fail
… (6,546 more characters)
```

### 153. `summarize[14].one.parts[0].summary` · agent · completed · 2.6 s

- Started 2026-12-28 23:41:43, ended 2026-12-28 23:41:46

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "section": "Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md: chunks 1010-1023 (14) ===\n\n\n## Qwen3-Coder: How to Run Locally | Unsloth Documentation\n\n# Qwen3-Coder: How to Run Locally | Unsloth Documentation\n\nSource: https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally, retrieved 2026-12-27\n\n\n## 🌠Qwen3-Coder: How to Run Locally\n\n# 🌠Qwen3-Coder: How to Run Locally\n\nRun Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.\n\nQwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.\n\nWe also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.\n\n**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:\n\n\n## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings\n\n### ⚙️ Recommended Settings\n\nQwen recommends these inference settings for both models:\n\n`temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`\n\n- **Temperature of 0.7**\n- Top_K of 20 \n- Min_P of 0.00 (optional, but 0.01 works well, llama.cpp default is 0.1) \n- Top_P of 0.8 \n- **Repetition Penalty of 1.05**\n- Chat template: \n- Recommended context output: 65,536 tokens (can be increased). Details here.\n\n**Chat template/prompt format with newlines un-rendered**\n\n**Chat template for tool calling** (Getting the current temperature for San Francisco). More details here for how to format tool calls.\n\n\n## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:\n\n### Run Qwen3-Coder-30B-A3B-Instruct:\n\nTo achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.\n\n**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.\n\nGiven that this is a non thinking model, there is no need to set `thinking=False` and the mo
… (7,094 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,518 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_14/parts_0`
- Speed: prefill 1,410 tokens/s (2.5 s), generation 74.6 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md** (Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md: chunks 1010-1023 (14) ===


## Qwen3-Coder: How to Run Locally | Unsloth Documentation

# Qwen3-Coder: How to Run Locally | Unsloth Documentation

Source: https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally, retrieved 2026-12-27


## 🌠Qwen3-Coder: How to Run Locally

# 🌠Qwen3-Coder: How to Run Locally

Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.

Qwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.

We also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.

**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings

### ⚙️ Recommended Settings

Qwen recommends these inference settings for both models:

`temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`

- **Temperature of 0.7**
- Top_K of 20 
- Min_P of 0.00 (optional, but 0.01 works well, llama.cpp default is 0.1) 
- Top_P of 0.8 
- **Repetition Penalty of 1.05**
- Chat template: 
- Recommended context output: 65,536 tokens (can be increased). Details here.

**Chat template/prompt format with newlines un-rendered**

**Chat template for tool calling** (Getting the current temperature for San Francisco). More details here for how to format tool calls.


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:

### Run Qwen3-Coder-30B-A3B-Instruct:

To achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.

Given that this is a non thinking model, there is no need to set `thinking=False` and the model does not generate `<think> </think>` blocks.


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

#### 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Install - `ollama`if you haven't already! You can only run models up to 32B in size.

- Run the model! Note you can call - `ollama serve`in another terminal if it fails! We include all our fixes and suggested parameters (temperature etc) in- `params`in our Hugging Face upload!


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

#### ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Obtain the latest - `llama.cpp`on GitHub here. You can follow the build instructions below as well. Change- `-DGGML_CUDA=ON`to- `-DGGML_CUDA=OFF`if you don't have a GPU or just want CPU inference.- **For Apple Mac / Metal devices**, set- `-DGGML_CUDA=OFF`then continue as usual - Metal support is on by default.

- You can directly pull from HuggingFace via: 
- Download the model via (after installing - `pip install huggingface_hub hf_transfer`). You can choose UD_Q4_K_XL or other quantized versions. If downloads get stuck, see Hugging Face Hub, XET debugging


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct:

### Run Qwen3-Coder-480B-A35B-Instruct:

To achieve inference speeds of 6+ tokens per second for our 1-bit quant, we recommend at least **150GB of unified memory** (combined VRAM and RAM) or **150GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the Q2_K_XL quant, which is 180GB, will require at least **180GB of unified memory** (VRAM + RAM) or **180GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.


## 🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial

#### 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial

For Coder-480B-A35B, we will specifically use Llama.cpp for optimized inference and a plethora of options.

- Obtain the latest - `llama.cpp`on GitHub here. You can follow the bui
… (4,538 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 154. `summarize[14].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:46, ended 2026-12-28 23:41:46

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)",
      "headers": [
        "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
        "🌠Qwen3-Coder: How to Run Locally",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > ⚙️ Recommended Settings",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct:",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-30B-A3B-Instruct: > ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct:",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 🛠️ Improving generation speed",
        "🌠Qwen3-Coder: How to Run Locally > 🖥️ Running Qwen3-Coder > Run Qwen3-Coder-480B-A35B-Instruct: > 📐How to fit long context (256K to 1M)",
        "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes",
        "🌠Qwen3-Coder: How to Run Locally > 🧰 Tool Calling Fixes > Using Tool Calling",
        "🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks"
      ],
      "first_chunk": 1010,
      "last_chunk": 1023,
      "chunk_count": 14
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)

Nothing on the focus.
```

### 155. `summarize[14].one.overview` · agent · completed · 1.9 s

- Started 2026-12-28 23:41:46, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 536 tokens in, 133 out, session `flow-synthesize_documents-0a1cdd73/summarize_14`
- Speed: prefill 1,683 tokens/s (0.3 s), generation 85.7 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## Overview

The document provides performance benchmarks for Qwen3-Coder: How to Run Locally. It does not contain information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points

* Nothing on the focus. [Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)]

## Open questions or gaps

The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

Result:

```text
## Overview

The document provides performance benchmarks for Qwen3-Coder: How to Run Locally. It does not contain information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points

* Nothing on the focus. [Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)]

## Open questions or gaps

The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 156. `summarize[14].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "overview": "## Overview\n\nThe document provides performance benchmarks for Qwen3-Coder: How to Run Locally. It does not contain information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n\n* Nothing on the focus. [Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)]\n\n## Open questions or gaps\n\nThe document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.",
  "with_parts": false,
  "parts": "## Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md

## Overview

The document provides performance benchmarks for Qwen3-Coder: How to Run Locally. It does not contain information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points

* Nothing on the focus. [Qwen3-Coder: How to Run Locally | Unsloth Documentation … 🌠Qwen3-Coder: How to Run Locally > 💡Performance Benchmarks (13 sections)]

## Open questions or gaps

The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 157. `summarize[15].one` · flow · completed · 8.2 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "file": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md

## In short:
The document provides a guide for the Qwen3.5-35B-A3B model regarding multimodal and tool calling capabilities. For this model, tool calls are defined using XML-style tags within the chat template, where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions. The model triggers calls by responding with `<tool_call>` tags. The document says nothing regarding differences between Qwen, Gemma, and Mistral.

## Key points:
* Qwen3.5-35B-A3B uses XML-style tags within its chat template to define tool calls [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Available tools must be declared in the system prompt using `<tools>` tags, which include `<function>` and `<parameter>` definitions [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* The model uses `<tool_call>` tags when a tool is required [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].

## Open questions or gaps:
* The document does not provide information on how Gemma or Mistral differ from Qwen.
```

### 158. `summarize[15].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:48 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md", "total_chunks": 8, "sections": [ { "header": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide", "first_chunk": 1024, "last_chunk": 1024, "chunk_count": 1 }, { "header": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses", "first_chunk": 1025, "last_chunk": 1030, "chunk_count": 6 }, { "header": "Qwen3.5-35B-A3B Tutorial:… |

Result:

```json
{
  "file_path": "local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "total_chunks": 8,
  "sections": [
    {
      "header": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
      "first_chunk": 1024,
      "last_chunk": 1024,
      "chunk_count": 1
    },
    {
      "header": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses",
      "first_chunk": 1025,
      "last_chunk": 1030,
      "chunk_count": 6
    },
    {
      "header": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool",
      "first_chunk": 1031,
      "last_chunk": 1031,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)",
      "headers": [
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool"
      ],
      "first_chunk": 1024,
      "last_chunk": 1031,
      "chunk_count": 8
    }
  ]
}
```

### 159. `summarize[15].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)",
      "headers": [
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool"
      ],
      "first_chunk": 1024,
      "last_chunk": 1031,
      "chunk_count": 8
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)",
    "headers": [
      "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
      "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses",
      "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool"
    ],
    "first_chunk": 1024,
    "last_chunk": 1031,
    "chunk_count": 8
  }
]
```

### 160. `summarize[15].one.parts` · loop · completed · 3.6 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:52

### 161. `summarize[15].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:48

Inputs:

```json
{
  "first_chunk": 1024,
  "last_chunk": 1031
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:48 | `knowledge_fetch_chunks` | {"first_chunk": 1024, "last_chunk": 1031} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md: chunks 1024-1031 (8) === ## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide # Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide Source: https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf, retrieved 2026-12-27 ## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses ## … |

Result:

```text
=== local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md: chunks 1024-1031 (8) ===


## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide

# Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide

Source: https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf, retrieved 2026-12-27


## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses

## This tutorial uses

Qwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.

- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.

- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") messages = [ {"role": "system", "content": "You are a concise technical assistant."}, {"role": "user", "content": "Explain how Mixture-of-Experts routing works in one paragraph."} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue your request.- **Pro tip:**The 3B active parameter count means inference is fast, but the MoE router still processes all 35B weights for routing. Expect ~2-4s per response on the hosted API. For batch workloads, use the `InferenceEndpoint` class for a dedicated instance.

- ## Step 3: Send Multimodal Prompts with Images and Video- Qwen3.5-35B-A3B accepts images and video frames directly in the chat message structure. Use the - `content`field as a l
… (4,205 more characters)
```

### 162. `summarize[15].one.parts[0].summary` · agent · completed · 3.5 s

- Started 2026-12-28 23:41:48, ended 2026-12-28 23:41:52

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "section": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md: chunks 1024-1031 (8) ===\n\n\n## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide\n\n# Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide\n\nSource: https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf, retrieved 2026-12-27\n\n\n## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses\n\n## This tutorial uses\n\nQwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.\n\n- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.\n\n- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model=\"Qwen/Qwen3.5-35B-A3B\") messages = [ {\"role\": \"system\", \"content\": \"You are a concise technical assistant.\"}, {\"role\": \"user\", \"content\": \"Explain how Mixture-of-Experts routing works in one paragraph.\"} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue 
… (4,779 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,513 tokens in, 137 out, session `flow-synthesize_documents-0a1cdd73/summarize_15/parts_0`
- Speed: prefill 1,384 tokens/s (1.8 s), generation 84.0 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md** (Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md: chunks 1024-1031 (8) ===


## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide

# Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide

Source: https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf, retrieved 2026-12-27


## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses

## This tutorial uses

Qwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.

- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.

- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") messages = [ {"role": "system", "content": "You are a concise technical assistant."}, {"role": "user", "content": "Explain how Mixture-of-Experts routing works in one paragraph."} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue your request.- **Pro tip:**The 3B active parameter count means inference is fast, but the MoE router still processes all 35B weights for routing. Expect ~2-4s per response on the hosted API. For batch workloads, use the `InferenceEndpoint` class for a dedicated instance.

- ## Step 3: Send Multimodal Prompts with Images and Video- Qwen3.5-35B-A3B accepts images and video frames directly in the chat message structure. Use the - `content`field as a list of typed parts:- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") # Image input messages = [ {"role": "user", "content": [ {"type": "image_url", "image_url": {"url": "https://example.com/chart.png"}}, {"type": "text", "text": "Describe the trend in this chart and identify the inflection point."} ]} ] response = client.chat_completion(messages=messages, max_tokens=1024) print(response.choices[0].message.content) # Video input (pass frames or a video URL) video_messages = [ {"role": "user", "content": [ {"type": "video", "video": {"url": "https://example.com/clip.mp4"}}, {"type": "text", "text": "Summarize the key actions in this 10-second clip."} ]} ]`- For local images, base64-encode them: - `data:image/png;base64,{b64_string}`. Video is typically sampled at 1-2 fps by the processor. Keep images under 10 MB and videos under 30 seconds for reliable API responses.- **Pro tip:**When sending local files, resize images to max 1344x1344 pixels before encoding. Oversized images cause the vision encoder to pad heavily, increasing token count and latency without improving accuracy.

- ## Step 4: Leverage Structured Tool/Function Calling- Qwen3.5-35B-A3B defines tool calls using XML-style tags in its chat template. You can trigger them by declaring available tools in the system prompt: - `system_prompt = """You can call the following tools: <tools> <function name="get_weather"> <parameter name="city" type="string" description="City name" /> <parameter name="units" type="string" description="celsius or fahrenheit" /> </function> <function name="search_web"> <parameter name="query" type="string" description="Search query" /> </function> </tools> When you need a tool, respond with: <tool_call> <function name="get_weather"> <parameter name="city">Tokyo</parameter> <parameter name="units">celsius</parameter> </function> </tool_call>""" messages = [ {"role": "system", "content": system_prompt}, {"role": "user", "co
… (2,235 more characters)
```

Answer:

```text
* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.
* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.
* When a tool is required, the model responds using `<tool_call>` tags.
* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

Result:

```text
* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.
* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.
* When a tool is required, the model responds using `<tool_call>` tags.
* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 163. `summarize[15].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:52, ended 2026-12-28 23:41:52

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)",
      "headers": [
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > This tutorial uses",
        "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool"
      ],
      "first_chunk": 1024,
      "last_chunk": 1031,
      "chunk_count": 8
    }
  ],
  "summaries": [
    "* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.\n* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.\n* When a tool is required, the model responds using `<tool_call>` tags.\n* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral."
  ]
}
```

Result:

```text
## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)

* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.
* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.
* When a tool is required, the model responds using `<tool_call>` tags.
* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 164. `summarize[15].one.overview` · agent · completed · 4.4 s

- Started 2026-12-28 23:41:52, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)\n\n* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.\n* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.\n* When a tool is required, the model responds using `<tool_call>` tags.\n* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 688 tokens in, 333 out, session `flow-synthesize_documents-0a1cdd73/summarize_15`
- Speed: prefill 1,239 tokens/s (0.6 s), generation 87.4 tokens/s (3.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)

* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.
* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.
* When a tool is required, the model responds using `<tool_call>` tags.
* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
</external_data>
```

Answer:

```text
## In short:
The document provides a guide for the Qwen3.5-35B-A3B model regarding multimodal and tool calling capabilities. For this model, tool calls are defined using XML-style tags within the chat template, where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions. The model triggers calls by responding with `<tool_call>` tags. The document says nothing regarding differences between Qwen, Gemma, and Mistral.

## Key points:
* Qwen3.5-35B-A3B uses XML-style tags within its chat template to define tool calls [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Available tools must be declared in the system prompt using `<tools>` tags, which include `<function>` and `<parameter>` definitions [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* The model uses `<tool_call>` tags when a tool is required [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].

## Open questions or gaps:
* The document does not provide information on how Gemma or Mistral differ from Qwen.
```

Result:

```text
## In short:
The document provides a guide for the Qwen3.5-35B-A3B model regarding multimodal and tool calling capabilities. For this model, tool calls are defined using XML-style tags within the chat template, where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions. The model triggers calls by responding with `<tool_call>` tags. The document says nothing regarding differences between Qwen, Gemma, and Mistral.

## Key points:
* Qwen3.5-35B-A3B uses XML-style tags within its chat template to define tool calls [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Available tools must be declared in the system prompt using `<tools>` tags, which include `<function>` and `<parameter>` definitions [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* The model uses `<tool_call>` tags when a tool is required [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].

## Open questions or gaps:
* The document does not provide information on how Gemma or Mistral differ from Qwen.
```

### 165. `summarize[15].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "overview": "## In short:\nThe document provides a guide for the Qwen3.5-35B-A3B model regarding multimodal and tool calling capabilities. For this model, tool calls are defined using XML-style tags within the chat template, where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions. The model triggers calls by responding with `<tool_call>` tags. The document says nothing regarding differences between Qwen, Gemma, and Mistral.\n\n## Key points:\n* Qwen3.5-35B-A3B uses XML-style tags within its chat template to define tool calls [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].\n* Available tools must be declared in the system prompt using `<tools>` tags, which include `<function>` and `<parameter>` definitions [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].\n* The model uses `<tool_call>` tags when a tool is required [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].\n* Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].\n\n## Open questions or gaps:\n* The document does not provide information on how Gemma or Mistral differ from Qwen.",
  "with_parts": false,
  "parts": "## Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide … Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide > Never miss a breakthrough AI tool (3 sections)\n\n* Qwen3.5-35B-A3B defines tool calls using XML-style tags within its chat template.\n* To trigger tool calls, available tools must be declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions.\n* When a tool is required, the model responds using `<tool_call>` tags.\n* It is recommended to include a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' to prevent the model from emitting empty `tool_call` tags.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral."
}
```

Result:

```text
# knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md

## In short:
The document provides a guide for the Qwen3.5-35B-A3B model regarding multimodal and tool calling capabilities. For this model, tool calls are defined using XML-style tags within the chat template, where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions. The model triggers calls by responding with `<tool_call>` tags. The document says nothing regarding differences between Qwen, Gemma, and Mistral.

## Key points:
* Qwen3.5-35B-A3B uses XML-style tags within its chat template to define tool calls [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Available tools must be declared in the system prompt using `<tools>` tags, which include `<function>` and `<parameter>` definitions [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* The model uses `<tool_call>` tags when a tool is required [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].
* Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide].

## Open questions or gaps:
* The document does not provide information on how Gemma or Mistral differ from Qwen.
```

### 166. `summarize[16].one` · flow · completed · 4.2 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:42:00

Inputs:

```json
{
  "file": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md

## In short:
The document says nothing on the focus. The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API]

## Open questions or gaps:
The document does not provide information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 167. `summarize[16].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:56 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md", "… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md", "total_chunks": 10, "sections": [ { "header": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling \| OneInfer", "first_chunk": 1032, "last_chunk": 1032, "chunk_count": 1 }, { "header": "Qwen3.7 Max API", "first_chunk": 1033, "last_chunk": 1041, "chunk_count": 9 } ], "windows": [ { "title": "Qwen3.7 Max API: model ID, 1M context an… |

Result:

```json
{
  "file_path": "local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "total_chunks": 10,
  "sections": [
    {
      "header": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
      "first_chunk": 1032,
      "last_chunk": 1032,
      "chunk_count": 1
    },
    {
      "header": "Qwen3.7 Max API",
      "first_chunk": 1033,
      "last_chunk": 1041,
      "chunk_count": 9
    }
  ],
  "windows": [
    {
      "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API",
      "headers": [
        "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
        "Qwen3.7 Max API"
      ],
      "first_chunk": 1032,
      "last_chunk": 1041,
      "chunk_count": 10
    }
  ]
}
```

### 168. `summarize[16].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API",
      "headers": [
        "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
        "Qwen3.7 Max API"
      ],
      "first_chunk": 1032,
      "last_chunk": 1041,
      "chunk_count": 10
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API",
    "headers": [
      "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
      "Qwen3.7 Max API"
    ],
    "first_chunk": 1032,
    "last_chunk": 1041,
    "chunk_count": 10
  }
]
```

### 169. `summarize[16].one.parts` · loop · completed · 2.4 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:59

### 170. `summarize[16].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:56

Inputs:

```json
{
  "first_chunk": 1032,
  "last_chunk": 1041
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:41:56 | `knowledge_fetch_chunks` | {"first_chunk": 1032, "last_chunk": 1041} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md: chunks 1032-1041 (10) === ## Qwen3.7 Max API: model ID, 1M context and agentic tool calling \| OneInfer # Qwen3.7 Max API: model ID, 1M context and agentic tool calling \| OneInfer Source: https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api, retrieved 2026-12-27 ## Qwen3.7 Max API # Qwen3.7 Max API Send `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-to… |

Result:

`````text
=== local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md: chunks 1032-1041 (10) ===


## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer

# Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer

Source: https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api, retrieved 2026-12-27


## Qwen3.7 Max API

# Qwen3.7 Max API

Send `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-token context**, vision inputs, reasoning, and agentic tool calling.

`Qwen/Qwen3.7-Max````
curl https://enterprise-api.oneinfer.ai/v1/ula/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "model": "Qwen/Qwen3.7-Max",
  "messages": [
    {
      "role": "user",
      "content": "Summarise the attached incident report in three bullet points."
    }
  ],
  "reasoning_effort": "medium",
  "max_tokens": 16000
}'

- max_tokens covers reasoning and the visible answer together, so a low cap can end a reply before any text appears.

Response fields (OpenAI chat completions shape)

- `choices[0].message.content`
- the answer text
- `choices[0].message.tool_calls`
- function calls, when tools are sent
- `choices[0].finish_reason`
- stop, length or tool_calls
- `usage.prompt_tokens`
- input tokens billed
- `usage.completion_tokens`
- output tokens billed, reasoning included

## Exact model ID and flagship agentic capabilities

Pass model: "Qwen/Qwen3.7-Max" to https://api.oneinfer.ai/v1/chat/completions. No separate key is needed (is_byok is false).

The live catalog lists text and image inputs, text output, a 1M-token context window, and tool calling enabled (is_tool_calling_enabled: true).

Qwen/Qwen3.7-Max

Alibaba’s flagship Qwen 3.7 model for frontier reasoning, coding, and 1M-context agentic workflows.

Catalog record (get-all-models, 8 Dec 2026)



{
  "model_name": "Qwen/Qwen3.7-Max",
  "input_modalities": ["text", "image"],
  "output_modalities": ["text"],
  "model_context_length": "1M",
  "is_tool_calling_enabled": true
}

### 1M-token window

Fits entire repositories or multi-hundred-page specs in one request.

### Agentic tool calling

Designed for multi-step coding and reasoning tool chains.

1M-context coding & tool-calling request



curl https://api.oneinfer.ai/v1/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.7-Max",
    "messages": [{"role": "user", "content": "Trace the race condition across these service files and propose a patch."}],
    "max_tokens": 8192
  }'

## Parameter reference and 1M-context prompt layout
For 1M-context coding agents, place unchanging repository files and tool schemas in the earliest messages so requests hit the $0.55/1M cached input rate on follow-up turns. Set max_tokens to 8,192 or higher and enable stream: true for long architectural responses.
Because Qwen3.7-Max supports both text and image inputs a
… (5,662 more characters)
`````

### 171. `summarize[16].one.parts[0].summary` · agent · completed · 2.3 s

- Started 2026-12-28 23:41:56, ended 2026-12-28 23:41:59

Inputs:

`````json
{
  "document": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "section": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md: chunks 1032-1041 (10) ===\n\n\n## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer\n\n# Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer\n\nSource: https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api, retrieved 2026-12-27\n\n\n## Qwen3.7 Max API\n\n# Qwen3.7 Max API\n\nSend `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-token context**, vision inputs, reasoning, and agentic tool calling.\n\n`Qwen/Qwen3.7-Max````\ncurl https://enterprise-api.oneinfer.ai/v1/ula/chat/completions \\\n  -H \"Authorization: Bearer $ONEINFER_API_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n  \"model\": \"Qwen/Qwen3.7-Max\",\n  \"messages\": [\n    {\n      \"role\": \"user\",\n      \"content\": \"Summarise the attached incident report in three bullet points.\"\n    }\n  ],\n  \"reasoning_effort\": \"medium\",\n  \"max_tokens\": 16000\n}'\n\n- max_tokens covers reasoning and the visible answer together, so a low cap can end a reply before any text appears.\n\nResponse fields (OpenAI chat completions shape)\n\n- `choices[0].message.content`\n- the answer text\n- `choices[0].message.tool_calls`\n- function calls, when tools are sent\n- `choices[0].finish_reason`\n- stop, length or tool_calls\n- `usage.prompt_tokens`\n- input tokens billed\n- `usage.completion_tokens`\n- output tokens billed, reasoning included\n\n## Exact model ID and flagship agentic capabilities\n\nPass model: \"Qwen/Qwen3.7-Max\" to https://api.oneinfer.ai/v1/chat/completions. No separate key is needed (is_byok is false).\n\nThe live catalog lists text and image inputs, text output, a 1M-token context window, and tool calling enabled (is_tool_calling_enabled: true).\n\nQwen/Qwen3.7-Max\n\nAlibaba’s flagship Qwen 3.7 model for frontier reasoning, coding, and 1M-context agentic workflows.\n\nCatalog record (get-all-models, 8 Dec 2026)\n\n\n\n{\n  \"model_name\": \"Qwen/Qwen3.7-Max\",\n  \"input_modalities\": [\"text\", \"image\"],\n  \"output_modalities\": [\"text\"],\n  \"model_context_length\": \"1M\",\n  \"is_tool_calling_enabled\": true\n}\n\n### 1M-token window\n\nFits entire repositories or multi-hundred-page specs in one request.\n\n### Agentic tool calling\n\nDesigned for multi-step coding and reasoning tool chains.\n\n1M-context coding & tool-calling request\n\n\n\ncurl https://api.oneinfer.ai/v1/chat/completions \\\n  -H \"Authorization: Bearer $ONEINFER_API_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"model\": \"Qwen/Qwen3.7-Max\",\n    \"messages\": [{\"r
… (6,249 more characters)
`````

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,032 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_16/parts_0`
- Speed: prefill 1,398 tokens/s (2.2 s), generation 77.4 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Summarize this part of **knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md** (Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md: chunks 1032-1041 (10) ===


## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer

# Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer

Source: https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api, retrieved 2026-12-27


## Qwen3.7 Max API

# Qwen3.7 Max API

Send `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-token context**, vision inputs, reasoning, and agentic tool calling.

`Qwen/Qwen3.7-Max````
curl https://enterprise-api.oneinfer.ai/v1/ula/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "model": "Qwen/Qwen3.7-Max",
  "messages": [
    {
      "role": "user",
      "content": "Summarise the attached incident report in three bullet points."
    }
  ],
  "reasoning_effort": "medium",
  "max_tokens": 16000
}'

- max_tokens covers reasoning and the visible answer together, so a low cap can end a reply before any text appears.

Response fields (OpenAI chat completions shape)

- `choices[0].message.content`
- the answer text
- `choices[0].message.tool_calls`
- function calls, when tools are sent
- `choices[0].finish_reason`
- stop, length or tool_calls
- `usage.prompt_tokens`
- input tokens billed
- `usage.completion_tokens`
- output tokens billed, reasoning included

## Exact model ID and flagship agentic capabilities

Pass model: "Qwen/Qwen3.7-Max" to https://api.oneinfer.ai/v1/chat/completions. No separate key is needed (is_byok is false).

The live catalog lists text and image inputs, text output, a 1M-token context window, and tool calling enabled (is_tool_calling_enabled: true).

Qwen/Qwen3.7-Max

Alibaba’s flagship Qwen 3.7 model for frontier reasoning, coding, and 1M-context agentic workflows.

Catalog record (get-all-models, 8 Dec 2026)



{
  "model_name": "Qwen/Qwen3.7-Max",
  "input_modalities": ["text", "image"],
  "output_modalities": ["text"],
  "model_context_length": "1M",
  "is_tool_calling_enabled": true
}

### 1M-token window

Fits entire repositories or multi-hundred-page specs in one request.

### Agentic tool calling

Designed for multi-step coding and reasoning tool chains.

1M-context coding & tool-calling request



curl https://api.oneinfer.ai/v1/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.7-Max",
    "messages": [{"role": "user", "content": "Trace the race condition across these service files and propose a patch."}],
    "max_tokens": 8192
  }'

## Parameter reference and 1M-context prompt layout
For 1M-context coding agents, place unchanging repository files and tool schemas in the earliest messages so requests hit the $0.55/1M cached input rate on follow-up turns. Set max_tokens to 8,192 or higher and enable stream: true for long architectural responses.
Because Qwen3.7-Max supports both text and image inputs alongside tool calling (is_tool_calling_enabled: true), you can combine system architecture diagrams, browser screenshots, and full-repo source files in one 1M-token request. Always read usage.prompt_tokens_details.cached_tokens on non-streamed checks to verify your prefix cache hit rate, and pass stream_options: {"include_usage": true} during SSE streaming. For multi-turn coding agents, compact resolved tool outputs every 10–15 turns so context stays fast and prefix caching remains effective.
| Parameter | Accepted values | Behavior | Recommended setting | 
|---|---|---|---|
| model | Qwen/Qwen3.7-Max | Case-sensitive; uppercase Q and M. | Exact string | 
| messages[].content | text + image_url parts | Multimodal input up to 1M tokens. | Static repo context first | 
| max_tokens | 1 to 1,000,000 minus prompt | Covers reasoning trace and visible reply. | 8,192–16,384 | 

| tools / tool_choice | OpenAI function schemas | Enabled for multi-step agentic tool loops. | Strict schemas | 
| stream | true / false | Streams output tokens over SSE. | true for long reviews | 
Set HTTP client timeouts to 120–180 seconds when sending 400K–900K token prompts.
Raise max_tokens above 8,192 if finish_reason is "length" on complex refactors.
Top up OneInfer credits on 402; apply jittered backoff on 429.
Never inject timestamps or request UUIDs into the first system message; move them to the final user turn.
### Diff-only output
Ask for unified diffs rather than full-file rewrites to keep $8.25/1M output tokens focused on changed lines.
### 1M total cap
Keep prompt_tokens + max_tokens within 1,000,000 tokens to avoid HTTP 400 context errors.
### Streamed interactive reviews
Enable stream: true for long 1M-context architectural audits so users see progress immediately.
### Tool-schema strictness
Define explicit required fields and enums in tools[] to avoid wasted $8.25/1M retry turns.
## Production configuration for 1M-context Qwen3.7 Max agents

When running Qwen/Qwen3.7-Max across 300K to 950K tokens, structure your request so un
… (3,633 more characters)
`````

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 172. `summarize[16].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:41:59, ended 2026-12-28 23:41:59

Inputs:

```json
{
  "windows": [
    {
      "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API",
      "headers": [
        "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
        "Qwen3.7 Max API"
      ],
      "first_chunk": 1032,
      "last_chunk": 1041,
      "chunk_count": 10
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API

Nothing on the focus.
```

### 173. `summarize[16].one.overview` · agent · completed · 1.6 s

- Started 2026-12-28 23:41:59, ended 2026-12-28 23:42:00

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 536 tokens in, 123 out, session `flow-synthesize_documents-0a1cdd73/summarize_16`
- Speed: prefill 1,739 tokens/s (0.3 s), generation 97.4 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short:
The document says nothing on the focus. The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API]

## Open questions or gaps:
The document does not provide information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short:
The document says nothing on the focus. The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API]

## Open questions or gaps:
The document does not provide information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 174. `summarize[16].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:42:00, ended 2026-12-28 23:42:00

Inputs:

```json
{
  "document": "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "overview": "## In short:\nThe document says nothing on the focus. The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points:\n* Nothing on the focus. [Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API]\n\n## Open questions or gaps:\nThe document does not provide information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md

## In short:
The document says nothing on the focus. The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points:
* Nothing on the focus. [Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer & Qwen3.7 Max API]

## Open questions or gaps:
The document does not provide information regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 175. `summarize[17].one` · flow · completed · 4.6 s

- Started 2026-12-28 23:42:00, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "file": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md

## In short
The document covers how tool parsing works in Ollama and provides an example of increasing the context window in Ollama to use 32k. The document says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* How tool parsing works in Ollama [How tool parsing works in Ollama]
* Example increasing the context window in Ollama to use 32k [Example increasing the context window in Ollama to use 32k (14 sections)]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 176. `summarize[17].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:00, ended 2026-12-28 23:42:00

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:00 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Streaming responses with tool calling · Ollama Blog.md", "total_chunks": 15, "sections": [ { "header": "Streaming responses with tool calling · Ollama Blog", "first_chunk": 1042, "last_chunk": 1042, "chunk_count": 1 }, { "header": "Streaming responses with tool calling > May 28, 2025", "first_chunk": 1043, "last_chunk": 1043, "chunk_count": 1 }, { "header": "Streaming responses with tool calling > May 28, 2025 > Get sta… |

Result:

```json
{
  "file_path": "local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "total_chunks": 15,
  "sections": [
    {
      "header": "Streaming responses with tool calling · Ollama Blog",
      "first_chunk": 1042,
      "last_chunk": 1042,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025",
      "first_chunk": 1043,
      "last_chunk": 1043,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > Get started",
      "first_chunk": 1044,
      "last_chunk": 1044,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > cURL",
      "first_chunk": 1045,
      "last_chunk": 1045,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > cURL > Output",
      "first_chunk": 1046,
      "last_chunk": 1046,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > Python",
      "first_chunk": 1047,
      "last_chunk": 1047,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > Python > Output",
      "first_chunk": 1048,
      "last_chunk": 1048,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > JavaScript",
      "first_chunk": 1049,
      "last_chunk": 1050,
      "chunk_count": 2
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > JavaScript > Output:",
      "first_chunk": 1051,
      "last_chunk": 1051,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Background",
      "first_chunk": 1052,
      "last_chunk": 1052,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Incremental Parser",
      "first_chunk": 1053,
      "last_chunk": 1053,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Accuracy",
      "first_chunk": 1054,
      "last_chunk": 1054,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Model Context Protocol (MCP)",
      "first_chunk": 1055,
      "last_chunk": 1055,
      "chunk_count": 1
    },
    {
      "header": "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k",
      "first_chunk": 1056,
      "last_chunk": 1056,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the 
… (1,474 more characters)
```

### 177. `summarize[17].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:01, ended 2026-12-28 23:42:01

Inputs:

```json
{
  "windows": [
    {
      "title": "Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)",
      "headers": [
        "Streaming responses with tool calling · Ollama Blog",
        "Streaming responses with tool calling > May 28, 2025",
        "Streaming responses with tool calling > May 28, 2025 > Get started",
        "Streaming responses with tool calling > May 28, 2025 > cURL",
        "Streaming responses with tool calling > May 28, 2025 > cURL > Output",
        "Streaming responses with tool calling > May 28, 2025 > Python",
        "Streaming responses with tool calling > May 28, 2025 > Python > Output",
        "Streaming responses with tool calling > May 28, 2025 > JavaScript",
        "Streaming responses with tool calling > May 28, 2025 > JavaScript > Output:",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Background",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Incremental Parser",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Accuracy",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Model Context Protocol (MCP)",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k"
      ],
      "first_chunk": 1042,
      "last_chunk": 1056,
      "chunk_count": 15
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)",
    "headers": [
      "Streaming responses with tool calling · Ollama Blog",
      "Streaming responses with tool calling > May 28, 2025",
      "Streaming responses with tool calling > May 28, 2025 > Get started",
      "Streaming responses with tool calling > May 28, 2025 > cURL",
      "Streaming responses with tool calling > May 28, 2025 > cURL > Output",
      "Streaming responses with tool calling > May 28, 2025 > Python",
      "Streaming responses with tool calling > May 28, 2025 > Python > Output",
      "Streaming responses with tool calling > May 28, 2025 > JavaScript",
      "Streaming responses with tool calling > May 28, 2025 > JavaScript > Output:",
      "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Background",
      "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Incremental Parser",
      "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Accuracy",
      "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Model Context Protocol (MCP)",
      "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k"
    ],
    "first_chunk": 1042,
    "last_chunk": 1056,
    "chunk_count": 15
  }
]
```

### 178. `summarize[17].one.parts` · loop · completed · 2.3 s

- Started 2026-12-28 23:42:01, ended 2026-12-28 23:42:03

### 179. `summarize[17].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:01, ended 2026-12-28 23:42:01

Inputs:

```json
{
  "first_chunk": 1042,
  "last_chunk": 1056
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:01 | `knowledge_fetch_chunks` | {"first_chunk": 1042, "last_chunk": 1056} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Streaming responses with tool calling · Ollama Blog.md: chunks 1042-1056 (15) === ## Streaming responses with tool calling · Ollama Blog # Streaming responses with tool calling · Ollama Blog Source: https://ollama.com/blog/streaming-tool, retrieved 2026-12-27 ## Streaming responses with tool calling > May 28, 2025 ## May 28, 2025 Ollama now supports streaming responses with tool calling. This enables all chat applications to stream… |

Result:

```text
=== local-prompts/Streaming responses with tool calling · Ollama Blog.md: chunks 1042-1056 (15) ===


## Streaming responses with tool calling · Ollama Blog

# Streaming responses with tool calling · Ollama Blog

Source: https://ollama.com/blog/streaming-tool, retrieved 2026-12-27


## Streaming responses with tool calling > May 28, 2025

## May 28, 2025

Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.

**Models that support using tools:**


## Streaming responses with tool calling > May 28, 2025 > Get started

### Get started

Download the latest version of Ollama


## Streaming responses with tool calling > May 28, 2025 > cURL

### cURL

An example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*

curl http://localhost:11434/api/chat -d '{
  "model": "qwen3",
  "messages": [
    {
      "role": "user",
      "content": "What is the weather today in Toronto?"
    }
  ],
  "stream": true,
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather for a location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The location to get the weather for, e.g. San Francisco, CA"
            },
            "format": {
              "type": "string",
              "description": "The format to return the weather in, e.g. 'celsius' or 'fahrenheit'",
              "enum": ["celsius", "fahrenheit"]
            }
          },
          "required": ["location", "format"]
        }
      }
    }
  ]
}'



## Streaming responses with tool calling > May 28, 2025 > cURL > Output

#### Output

...
{
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:57.641643Z",
  "message": {
    "role": "assistant",
    "content": "celsius"
  },
  "done": false
}
 {
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:57.673559Z",
  "message": {
    "role": "assistant",
    "content": "</think>"
  },
  "done": false
}
{
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:58.100509Z",
  "message": {
    "role": "assistant",
    "content": "",
    "tool_calls": [
      {
        "function": {
          "name": "get_current_weather",
          "arguments": {
            "format": "celsius",
            "location": "Toronto"
          }
        }
      }
    ]
  },
  "done": false
}
...



## Streaming responses with tool calling > May 28, 2025 > Python

### Python

Install the latest version of the Ollama Python library:

pip install -U ollama


An example of Ollama using a mathematical function:

# Define the python function
def add_two_numbers(a: int, b: int) -> int:
  """
  Add two numbers
  Args:
    a (set): The first number as an int
    b (set): The second number as an int
  Returns:
    int: The sum of the two numbers
  """
… (6,131 more characters)
```

### 180. `summarize[17].one.parts[0].summary` · agent · completed · 2.3 s

- Started 2026-12-28 23:42:01, ended 2026-12-28 23:42:03

Inputs:

```json
{
  "document": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "section": "Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Streaming responses with tool calling · Ollama Blog.md: chunks 1042-1056 (15) ===\n\n\n## Streaming responses with tool calling · Ollama Blog\n\n# Streaming responses with tool calling · Ollama Blog\n\nSource: https://ollama.com/blog/streaming-tool, retrieved 2026-12-27\n\n\n## Streaming responses with tool calling > May 28, 2025\n\n## May 28, 2025\n\nOllama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.\n\n**Models that support using tools:**\n\n\n## Streaming responses with tool calling > May 28, 2025 > Get started\n\n### Get started\n\nDownload the latest version of Ollama\n\n\n## Streaming responses with tool calling > May 28, 2025 > cURL\n\n### cURL\n\nAn example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*\n\ncurl http://localhost:11434/api/chat -d '{\n  \"model\": \"qwen3\",\n  \"messages\": [\n    {\n      \"role\": \"user\",\n      \"content\": \"What is the weather today in Toronto?\"\n    }\n  ],\n  \"stream\": true,\n  \"tools\": [\n    {\n      \"type\": \"function\",\n      \"function\": {\n        \"name\": \"get_current_weather\",\n        \"description\": \"Get the current weather for a location\",\n        \"parameters\": {\n          \"type\": \"object\",\n          \"properties\": {\n            \"location\": {\n              \"type\": \"string\",\n              \"description\": \"The location to get the weather for, e.g. San Francisco, CA\"\n            },\n            \"format\": {\n              \"type\": \"string\",\n              \"description\": \"The format to return the weather in, e.g. 'celsius' or 'fahrenheit'\",\n              \"enum\": [\"celsius\", \"fahrenheit\"]\n            }\n          },\n          \"required\": [\"location\", \"format\"]\n        }\n      }\n    }\n  ]\n}'\n\n\n\n## Streaming responses with tool calling > May 28, 2025 > cURL > Output\n\n#### Output\n\n...\n{\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:57.641643Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"celsius\"\n  },\n  \"done\": false\n}\n {\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:57.673559Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"</think>\"\n  },\n  \"done\": false\n}\n{\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:58.100509Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"\",\n    \"tool_c
… (7,096 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,985 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_17/parts_0`
- Speed: prefill 1,397 tokens/s (2.1 s), generation 78.1 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md** (Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Streaming responses with tool calling · Ollama Blog.md: chunks 1042-1056 (15) ===


## Streaming responses with tool calling · Ollama Blog

# Streaming responses with tool calling · Ollama Blog

Source: https://ollama.com/blog/streaming-tool, retrieved 2026-12-27


## Streaming responses with tool calling > May 28, 2025

## May 28, 2025

Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.

**Models that support using tools:**


## Streaming responses with tool calling > May 28, 2025 > Get started

### Get started

Download the latest version of Ollama


## Streaming responses with tool calling > May 28, 2025 > cURL

### cURL

An example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*

curl http://localhost:11434/api/chat -d '{
  "model": "qwen3",
  "messages": [
    {
      "role": "user",
      "content": "What is the weather today in Toronto?"
    }
  ],
  "stream": true,
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather for a location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The location to get the weather for, e.g. San Francisco, CA"
            },
            "format": {
              "type": "string",
              "description": "The format to return the weather in, e.g. 'celsius' or 'fahrenheit'",
              "enum": ["celsius", "fahrenheit"]
            }
          },
          "required": ["location", "format"]
        }
      }
    }
  ]
}'



## Streaming responses with tool calling > May 28, 2025 > cURL > Output

#### Output

...
{
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:57.641643Z",
  "message": {
    "role": "assistant",
    "content": "celsius"
  },
  "done": false
}
 {
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:57.673559Z",
  "message": {
    "role": "assistant",
    "content": "</think>"
  },
  "done": false
}
{
  "model": "qwen3",
  "created_at": "2025-05-27T22:54:58.100509Z",
  "message": {
    "role": "assistant",
    "content": "",
    "tool_calls": [
      {
        "function": {
          "name": "get_current_weather",
          "arguments": {
            "format": "celsius",
            "location": "Toronto"
          }
        }
      }
    ]
  },
  "done": false
}
...



## Streaming responses with tool calling > May 28, 2025 > Python

### Python

Install the latest version of the Ollama Python library:

pip install -U ollama


An example of Ollama using a mathematical function:

# Define the python function
def add_two_numbers(a: int, b: int) -> int:
  """
  Add two numbers
  Args:
    a (set): The first number as an int
    b (set): The second number as an int
  Returns:
    int: The sum of the two numbers
  """
  return a + b
  
from ollama import chat, ChatResponse 
messages = [{'role': 'user', 'content': 'what is three minus one?'}]
response: ChatResponse = chat(
  model='qwen3',
  messages=messages,
  tools=[add_two_numbers], # Python SDK supports passing tools as functions
  stream=True
)
for chunk in response:
	# Print model content
  print(chunk.message.content, end='', flush=True)
  # Print the tool call
  if chunk.message.tool_calls:
    print(chunk.message.tool_calls)



## Streaming responses with tool calling > May 28, 2025 > Python > Output

#### Output

<think>
Okay, the user is asking ...
</think>
[ToolCall(function=Function(name='add_two_numbers', arguments={'a': 3, 'b': 1}))]



## Streaming responses with tool calling > May 28, 2025 > JavaScript

### JavaScript

Install the latest version of the Ollama JavaScript library:

npm i ollama


An example of Ollama using a mathematical function:

import ollama from 'ollama';
# Describe the tool schema
const addTool = {
    type: 'function',
    function: {
        name: 'addTwoNumbers',
        description: 'Add two numbers together',
        parameters: {
            type: 'object',
            required: ['a', 'b'],
            properties: {
                a: { type: 'number', description: 'The first number' },
                b: { type: 'number', description: 'The second number' }
            }
        }
    }
};
async function run(model: string) {
    const messages = [{ role: 'user', content: 'What is 2 plus 3?' }];
    console.log('Question:', messages[0].content);
    for await (const chunk of await ollama.chat({
        model: model,
        messages: messages,
        tools: [addTool],
        stream: true
    })) {
        if (chunk.message.tool_calls) {
            // Print tool calls from the response
            for (const tool of chunk.message.tool_calls) {
                console.log('Tool call:', tool);
            }
        } else {
		    
… (4,204 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 181. `summarize[17].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:42:03, ended 2026-12-28 23:42:03

Inputs:

```json
{
  "windows": [
    {
      "title": "Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)",
      "headers": [
        "Streaming responses with tool calling · Ollama Blog",
        "Streaming responses with tool calling > May 28, 2025",
        "Streaming responses with tool calling > May 28, 2025 > Get started",
        "Streaming responses with tool calling > May 28, 2025 > cURL",
        "Streaming responses with tool calling > May 28, 2025 > cURL > Output",
        "Streaming responses with tool calling > May 28, 2025 > Python",
        "Streaming responses with tool calling > May 28, 2025 > Python > Output",
        "Streaming responses with tool calling > May 28, 2025 > JavaScript",
        "Streaming responses with tool calling > May 28, 2025 > JavaScript > Output:",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Background",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Incremental Parser",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Accuracy",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Model Context Protocol (MCP)",
        "Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k"
      ],
      "first_chunk": 1042,
      "last_chunk": 1056,
      "chunk_count": 15
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)

Nothing on the focus.
```

### 182. `summarize[17].one.overview` · agent · completed · 2.2 s

- Started 2026-12-28 23:42:03, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "document": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 545 tokens in, 152 out, session `flow-synthesize_documents-0a1cdd73/summarize_17`
- Speed: prefill 1,733 tokens/s (0.3 s), generation 86.8 tokens/s (1.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document covers how tool parsing works in Ollama and provides an example of increasing the context window in Ollama to use 32k. The document says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* How tool parsing works in Ollama [How tool parsing works in Ollama]
* Example increasing the context window in Ollama to use 32k [Example increasing the context window in Ollama to use 32k (14 sections)]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

Result:

```text
## In short
The document covers how tool parsing works in Ollama and provides an example of increasing the context window in Ollama to use 32k. The document says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* How tool parsing works in Ollama [How tool parsing works in Ollama]
* Example increasing the context window in Ollama to use 32k [Example increasing the context window in Ollama to use 32k (14 sections)]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 183. `summarize[17].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "document": "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "overview": "## In short\nThe document covers how tool parsing works in Ollama and provides an example of increasing the context window in Ollama to use 32k. The document says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n* How tool parsing works in Ollama [How tool parsing works in Ollama]\n* Example increasing the context window in Ollama to use 32k [Example increasing the context window in Ollama to use 32k (14 sections)]\n\n## Open questions or gaps\nThe document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.",
  "with_parts": false,
  "parts": "## Streaming responses with tool calling · Ollama Blog … Streaming responses with tool calling > May 28, 2025 > How tool parsing works in Ollama > Example increasing the context window in Ollama to use 32k (14 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md

## In short
The document covers how tool parsing works in Ollama and provides an example of increasing the context window in Ollama to use 32k. The document says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* How tool parsing works in Ollama [How tool parsing works in Ollama]
* Example increasing the context window in Ollama to use 32k [Example increasing the context window in Ollama to use 32k (14 sections)]

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.
```

### 184. `summarize[18].one` · flow · completed · 3.3 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:08

Inputs:

```json
{
  "file": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md

## In short
The document provides an example of using Python with Pydantic for structured output with Ollama. It says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* The document provides an example of using Python with Pydantic [Example: Python with Pydantic].

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 185. `summarize[18].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:05 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md", "max_ch… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Structured output with Ollama- get reliable JSON from a local model.md", "total_chunks": 7, "sections": [ { "header": "Structured output with Ollama: get reliable JSON from a local model", "first_chunk": 1064, "last_chunk": 1065, "chunk_count": 2 }, { "header": "Structured output with Ollama: get reliable JSON from a local model > The two modes", "first_chunk": 1066, "last_chunk": 1066, "chunk_count": 1 }, { "header": "… |

Result:

```json
{
  "file_path": "local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "total_chunks": 7,
  "sections": [
    {
      "header": "Structured output with Ollama: get reliable JSON from a local model",
      "first_chunk": 1064,
      "last_chunk": 1065,
      "chunk_count": 2
    },
    {
      "header": "Structured output with Ollama: get reliable JSON from a local model > The two modes",
      "first_chunk": 1066,
      "last_chunk": 1066,
      "chunk_count": 1
    },
    {
      "header": "Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema",
      "first_chunk": 1067,
      "last_chunk": 1067,
      "chunk_count": 1
    },
    {
      "header": "Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic",
      "first_chunk": 1068,
      "last_chunk": 1070,
      "chunk_count": 3
    }
  ],
  "windows": [
    {
      "title": "Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)",
      "headers": [
        "Structured output with Ollama: get reliable JSON from a local model",
        "Structured output with Ollama: get reliable JSON from a local model > The two modes",
        "Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema",
        "Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic"
      ],
      "first_chunk": 1064,
      "last_chunk": 1070,
      "chunk_count": 7
    }
  ]
}
```

### 186. `summarize[18].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)",
      "headers": [
        "Structured output with Ollama: get reliable JSON from a local model",
        "Structured output with Ollama: get reliable JSON from a local model > The two modes",
        "Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema",
        "Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic"
      ],
      "first_chunk": 1064,
      "last_chunk": 1070,
      "chunk_count": 7
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)",
    "headers": [
      "Structured output with Ollama: get reliable JSON from a local model",
      "Structured output with Ollama: get reliable JSON from a local model > The two modes",
      "Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema",
      "Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic"
    ],
    "first_chunk": 1064,
    "last_chunk": 1070,
    "chunk_count": 7
  }
]
```

### 187. `summarize[18].one.parts` · loop · completed · 1.5 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:07

### 188. `summarize[18].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:05

Inputs:

```json
{
  "first_chunk": 1064,
  "last_chunk": 1070
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:05 | `knowledge_fetch_chunks` | {"first_chunk": 1064, "last_chunk": 1070} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Structured output with Ollama- get reliable JSON from a local model.md: chunks 1064-1070 (7) === ## Structured output with Ollama: get reliable JSON from a local model # Structured output with Ollama: get reliable JSON from a local model Source: https://runitlocal.io/learn/structured-output-json-with-ollama, retrieved 2026-12-27 - Learn - Make it useful # Structured output with Ollama: get reliable JSON from a local model Use Ollam… |

Result:

`````text
=== local-prompts/Structured output with Ollama- get reliable JSON from a local model.md: chunks 1064-1070 (7) ===


## Structured output with Ollama: get reliable JSON from a local model

# Structured output with Ollama: get reliable JSON from a local model

Source: https://runitlocal.io/learn/structured-output-json-with-ollama, retrieved 2026-12-27

- Learn
- Make it useful

# Structured output with Ollama: get reliable JSON from a local model

Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.

**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass

`"json"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.


## Structured output with Ollama: get reliable JSON from a local model > The two modes

## The two modes

| `format`value | What you get | Use it when | 
|---|---|---|
| `"json"` | Valid JSON, any shape | Quick tests, or the shape varies | 
| A JSON schema | JSON matching your fields and types | Anything a program will read |

Ollama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.


## Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema

## Example: curl with a schema

curl http://localhost:11434/api/chat -d '{
  "model": "qwen3:8b",
  "stream": false,
  "messages": [{"role": "user", "content": "Maria is 34 and lives in Lisbon. Return her name, city and age as JSON."}],
  "format": {
    "type": "object",
    "properties": {
      "name": {"type": "string"},
      "city": {"type": "string"},
      "age": {"type": "integer"}
    },
    "required": ["name", "city", "age"]
  }
}'


The JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.


## Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic

## Example: Python with Pydantic

Ollama's Python library works neatly with Pydantic: define the shape as a class, pass its schema, and validate the reply back into the class.

`pip install ollama pydantic````
from ollama import chat
from pydantic import BaseModel
class Person(BaseModel):
    name: str
    city: str
    age: int
r = chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": "Maria is 34 and lives in Lisbon. Return her name, city and age as JSON."}],
    format=Person.model_json_schema(),
    options={"temperature": 0},
)
person = 
… (2,274 more characters)
`````

### 189. `summarize[18].one.parts[0].summary` · agent · completed · 1.5 s

- Started 2026-12-28 23:42:05, ended 2026-12-28 23:42:07

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "section": "Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Structured output with Ollama- get reliable JSON from a local model.md: chunks 1064-1070 (7) ===\n\n\n## Structured output with Ollama: get reliable JSON from a local model\n\n# Structured output with Ollama: get reliable JSON from a local model\n\nSource: https://runitlocal.io/learn/structured-output-json-with-ollama, retrieved 2026-12-27\n\n- Learn\n- Make it useful\n\n# Structured output with Ollama: get reliable JSON from a local model\n\nUse Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.\n\n**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass\n\n`\"json\"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.\n\n\n## Structured output with Ollama: get reliable JSON from a local model > The two modes\n\n## The two modes\n\n| `format`value | What you get | Use it when | \n|---|---|---|\n| `\"json\"` | Valid JSON, any shape | Quick tests, or the shape varies | \n| A JSON schema | JSON matching your fields and types | Anything a program will read |\n\nOllama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.\n\n\n## Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema\n\n## Example: curl with a schema\n\ncurl http://localhost:11434/api/chat -d '{\n  \"model\": \"qwen3:8b\",\n  \"stream\": false,\n  \"messages\": [{\"role\": \"user\", \"content\": \"Maria is 34 and lives in Lisbon. Return her name, city and age as JSON.\"}],\n  \"format\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"name\": {\"type\": \"string\"},\n      \"city\": {\"type\": \"string\"},\n      \"age\": {\"type\": \"integer\"}\n    },\n    \"required\": [\"name\", \"city\", \"age\"]\n  }\n}'\n\n\nThe JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.\n\n\n## Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic\n\n## Example
… (2,905 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,869 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_18/parts_0`
- Speed: prefill 1,355 tokens/s (1.4 s), generation 76.5 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Summarize this part of **knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md** (Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Structured output with Ollama- get reliable JSON from a local model.md: chunks 1064-1070 (7) ===


## Structured output with Ollama: get reliable JSON from a local model

# Structured output with Ollama: get reliable JSON from a local model

Source: https://runitlocal.io/learn/structured-output-json-with-ollama, retrieved 2026-12-27

- Learn
- Make it useful

# Structured output with Ollama: get reliable JSON from a local model

Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.

**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass

`"json"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.


## Structured output with Ollama: get reliable JSON from a local model > The two modes

## The two modes

| `format`value | What you get | Use it when | 
|---|---|---|
| `"json"` | Valid JSON, any shape | Quick tests, or the shape varies | 
| A JSON schema | JSON matching your fields and types | Anything a program will read |

Ollama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.


## Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema

## Example: curl with a schema

curl http://localhost:11434/api/chat -d '{
  "model": "qwen3:8b",
  "stream": false,
  "messages": [{"role": "user", "content": "Maria is 34 and lives in Lisbon. Return her name, city and age as JSON."}],
  "format": {
    "type": "object",
    "properties": {
      "name": {"type": "string"},
      "city": {"type": "string"},
      "age": {"type": "integer"}
    },
    "required": ["name", "city", "age"]
  }
}'


The JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.


## Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic

## Example: Python with Pydantic

Ollama's Python library works neatly with Pydantic: define the shape as a class, pass its schema, and validate the reply back into the class.

`pip install ollama pydantic````
from ollama import chat
from pydantic import BaseModel
class Person(BaseModel):
    name: str
    city: str
    age: int
r = chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": "Maria is 34 and lives in Lisbon. Return her name, city and age as JSON."}],
    format=Person.model_json_schema(),
    options={"temperature": 0},
)
person = Person.model_validate_json(r.message.content)
print(person.name, person.city, person.age)

Lists work the same way. For a classifier, give a field a fixed set of choices with an `enum` in the schema, like `"category": {"type": "string", "enum": ["invoice", "receipt", "other"]}`, and the model can only pick one of them.
## Tips that make it reliable
- **Say "JSON" in the prompt too.**Describe what you want, even with a schema. The model fills fields better when it knows what they're for. With plain- `"json"`mode this matters even more.
- **Set temperature to 0.**Extraction should be consistent, not creative.
- **Allow "unknown".**If a value might be missing, make the field optional or allow- `null`. Otherwise the model will invent something to fill the required slot.
- **Keep schemas flat and small.**Five clear fields beat a deeply nested object, especially on small models.
- **Use clear field names.**- `invoice_total_usd`gets better answers than- `amt`.
- **Turn off thinking for simple extraction.**With Qwen3 models, set- `"think": false`in the request. It's faster, and extraction rarely needs reasoning.
- **Validate anyway.**Check values make sense, like dates in the past and totals above zero, before trusting them.
## Which model to use
Extraction and classification are some of the easiest jobs for a model, so start small.

- **Qwen3 4B:**classifying, tagging, pulling obvious fields. Very fast.
- **Qwen3 8B:**messier input like emails and scanned-then-OCR'd text.
- **Qwen3 14B:**long documents, or fields that need judgement.
For a batch job, speed is multiplied by the number of items. Here's an 8 GB RTX 4060 from our calculator:
Qwen3 4B at about 60 tok/s finishes a short JSON reply almost instantly; most of the time goes on reading the input. Test on 20 real examples with 4B and 8B, compare, and pick the smaller one if it gets them right. More on choosing in the best small model for scripts.
## Where to go next
To run this o
… (330 more characters)
`````

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 190. `summarize[18].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:42:07, ended 2026-12-28 23:42:07

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)",
      "headers": [
        "Structured output with Ollama: get reliable JSON from a local model",
        "Structured output with Ollama: get reliable JSON from a local model > The two modes",
        "Structured output with Ollama: get reliable JSON from a local model > Example: curl with a schema",
        "Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic"
      ],
      "first_chunk": 1064,
      "last_chunk": 1070,
      "chunk_count": 7
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)

Nothing on the focus.
```

### 191. `summarize[18].one.overview` · agent · completed · 1.6 s

- Started 2026-12-28 23:42:07, ended 2026-12-28 23:42:08

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 534 tokens in, 111 out, session `flow-synthesize_documents-0a1cdd73/summarize_18`
- Speed: prefill 1,716 tokens/s (0.3 s), generation 91.9 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document provides an example of using Python with Pydantic for structured output with Ollama. It says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* The document provides an example of using Python with Pydantic [Example: Python with Pydantic].

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short
The document provides an example of using Python with Pydantic for structured output with Ollama. It says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* The document provides an example of using Python with Pydantic [Example: Python with Pydantic].

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 192. `summarize[18].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:42:08, ended 2026-12-28 23:42:08

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "overview": "## In short\nThe document provides an example of using Python with Pydantic for structured output with Ollama. It says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n## Key points\n* The document provides an example of using Python with Pydantic [Example: Python with Pydantic].\n\n## Open questions or gaps\nThe document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## Structured output with Ollama: get reliable JSON from a local model … Structured output with Ollama: get reliable JSON from a local model > Example: Python with Pydantic (4 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md

## In short
The document provides an example of using Python with Pydantic for structured output with Ollama. It says nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

## Key points
* The document provides an example of using Python with Pydantic [Example: Python with Pydantic].

## Open questions or gaps
The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 193. `summarize[19].one` · flow · completed · 2.7 s

- Started 2026-12-28 23:42:08, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "file": "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Structured Output – Developer APIs.md

## In short
The document covers Structured Output > Community across six sections. It says nothing regarding the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.

## Key points
* The document covers Structured Output > Community across six sections.

## Open questions or gaps
* The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 194. `summarize[19].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:08, ended 2026-12-28 23:42:08

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:08 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Structured Output – Developer APIs.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Structured Output – Developer APIs.md", "total_chunks": 7, "sections": [ { "header": "Structured Output – Developer APIs", "first_chunk": 1057, "last_chunk": 1057, "chunk_count": 1 }, { "header": "Structured Output", "first_chunk": 1058, "last_chunk": 1058, "chunk_count": 1 }, { "header": "Structured Output > Start LM Studio as a server", "first_chunk": 1059, "last_chunk": 1059, "chunk_count": 1 }, { "header": "Structur… |

Result:

```json
{
  "file_path": "local-prompts/Structured Output – Developer APIs.md",
  "total_chunks": 7,
  "sections": [
    {
      "header": "Structured Output – Developer APIs",
      "first_chunk": 1057,
      "last_chunk": 1057,
      "chunk_count": 1
    },
    {
      "header": "Structured Output",
      "first_chunk": 1058,
      "last_chunk": 1058,
      "chunk_count": 1
    },
    {
      "header": "Structured Output > Start LM Studio as a server",
      "first_chunk": 1059,
      "last_chunk": 1059,
      "chunk_count": 1
    },
    {
      "header": "Structured Output > Structured Output",
      "first_chunk": 1060,
      "last_chunk": 1061,
      "chunk_count": 2
    },
    {
      "header": "Structured Output > Structured output engine",
      "first_chunk": 1062,
      "last_chunk": 1062,
      "chunk_count": 1
    },
    {
      "header": "Structured Output > Community",
      "first_chunk": 1063,
      "last_chunk": 1063,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Structured Output – Developer APIs … Structured Output > Community (6 sections)",
      "headers": [
        "Structured Output – Developer APIs",
        "Structured Output",
        "Structured Output > Start LM Studio as a server",
        "Structured Output > Structured Output",
        "Structured Output > Structured output engine",
        "Structured Output > Community"
      ],
      "first_chunk": 1057,
      "last_chunk": 1063,
      "chunk_count": 7
    }
  ]
}
```

### 195. `summarize[19].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:08, ended 2026-12-28 23:42:09

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured Output – Developer APIs … Structured Output > Community (6 sections)",
      "headers": [
        "Structured Output – Developer APIs",
        "Structured Output",
        "Structured Output > Start LM Studio as a server",
        "Structured Output > Structured Output",
        "Structured Output > Structured output engine",
        "Structured Output > Community"
      ],
      "first_chunk": 1057,
      "last_chunk": 1063,
      "chunk_count": 7
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Structured Output – Developer APIs … Structured Output > Community (6 sections)",
    "headers": [
      "Structured Output – Developer APIs",
      "Structured Output",
      "Structured Output > Start LM Studio as a server",
      "Structured Output > Structured Output",
      "Structured Output > Structured output engine",
      "Structured Output > Community"
    ],
    "first_chunk": 1057,
    "last_chunk": 1063,
    "chunk_count": 7
  }
]
```

### 196. `summarize[19].one.parts` · loop · completed · 1.0 s

- Started 2026-12-28 23:42:09, ended 2026-12-28 23:42:10

### 197. `summarize[19].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:09, ended 2026-12-28 23:42:09

Inputs:

```json
{
  "first_chunk": 1057,
  "last_chunk": 1063
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:09 | `knowledge_fetch_chunks` | {"first_chunk": 1057, "last_chunk": 1063} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Structured Output – Developer APIs.md: chunks 1057-1063 (7) === ## Structured Output – Developer APIs # Structured Output – Developer APIs Source: https://lmstudio.ai/docs/developer/openai-compat/structured-output, retrieved 2026-12-27 ## Structured Output # Structured Output Enforce LLM response formats using JSON schemas. You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completi… |

Result:

```text
=== local-prompts/Structured Output – Developer APIs.md: chunks 1057-1063 (7) ===


## Structured Output – Developer APIs

# Structured Output – Developer APIs

Source: https://lmstudio.ai/docs/developer/openai-compat/structured-output, retrieved 2026-12-27


## Structured Output

# Structured Output

Enforce LLM response formats using JSON schemas.

You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).


## Structured Output > Start LM Studio as a server

### Start LM Studio as a server

To use LM Studio programmatically from your own code, run LM Studio as a local server.

You can turn on the server from the "Developer" tab in LM Studio, or via the `lms` CLI:

Install `lms` by running `npx lmstudio install-cli`

This will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.


## Structured Output > Structured Output

### Structured Output

The API supports structured JSON outputs through the `/v1/chat/completions` endpoint when given a JSON schema. Doing this will cause the LLM to respond in valid JSON conforming to the schema provided.

It follows the same format as OpenAI's recently announced Structured Output API and is expected to work via the OpenAI client SDKs.

**Example using  curl**

This example demonstrates a structured output request using the `curl` utility.

To run this example on Mac or Linux, use any terminal. On Windows, use Git Bash.

All parameters recognized by `/v1/chat/completions` will be honored, and the JSON schema should be provided in the `json_schema` field of `response_format`.

The JSON object will be provided in `string` form in the typical response field, `choices[0].message.content`, and will need to be parsed into a JSON object.

**Example using  python**

**Important**: Not all models are capable of structured output, particularly LLMs below 7B parameters.

Check the model card README if you are unsure if the model supports structured output.


## Structured Output > Structured output engine

### Structured output engine

- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.
- For `MLX`models: using Outlines.

The MLX implementation is available on Github: lmstudio-ai/mlx-engine.


## Structured Output > Community

### Community

Chat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server.
```

### 198. `summarize[19].one.parts[0].summary` · agent · completed · 1.0 s

- Started 2026-12-28 23:42:09, ended 2026-12-28 23:42:10

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "section": "Structured Output – Developer APIs … Structured Output > Community (6 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Structured Output – Developer APIs.md: chunks 1057-1063 (7) ===\n\n\n## Structured Output – Developer APIs\n\n# Structured Output – Developer APIs\n\nSource: https://lmstudio.ai/docs/developer/openai-compat/structured-output, retrieved 2026-12-27\n\n\n## Structured Output\n\n# Structured Output\n\nEnforce LLM response formats using JSON schemas.\n\nYou can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).\n\n\n## Structured Output > Start LM Studio as a server\n\n### Start LM Studio as a server\n\nTo use LM Studio programmatically from your own code, run LM Studio as a local server.\n\nYou can turn on the server from the \"Developer\" tab in LM Studio, or via the `lms` CLI:\n\nInstall `lms` by running `npx lmstudio install-cli`\n\nThis will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.\n\n\n## Structured Output > Structured Output\n\n### Structured Output\n\nThe API supports structured JSON outputs through the `/v1/chat/completions` endpoint when given a JSON schema. Doing this will cause the LLM to respond in valid JSON conforming to the schema provided.\n\nIt follows the same format as OpenAI's recently announced Structured Output API and is expected to work via the OpenAI client SDKs.\n\n**Example using  curl**\n\nThis example demonstrates a structured output request using the `curl` utility.\n\nTo run this example on Mac or Linux, use any terminal. On Windows, use Git Bash.\n\nAll parameters recognized by `/v1/chat/completions` will be honored, and the JSON schema should be provided in the `json_schema` field of `response_format`.\n\nThe JSON object will be provided in `string` form in the typical response field, `choices[0].message.content`, and will need to be parsed into a JSON object.\n\n**Example using  python**\n\n**Important**: Not all models are capable of structured output, particularly LLMs below 7B parameters.\n\nCheck the model card README if you are unsure if the model supports structured output.\n\n\n## Structured Output > Structured output engine\n\n### Structured output engine\n\n- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.\n- For `MLX`models: using Outlines.\n\nThe MLX implementation is available on Github: lmstudio-ai/mlx-engine.\n\n\n## Structured Output > Community\n\n### Community\n\nChat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,032 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_19/parts_0`
- Speed: prefill 1,168 tokens/s (0.9 s), generation 77.9 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Structured Output – Developer APIs.md** (Structured Output – Developer APIs … Structured Output > Community (6 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Structured Output – Developer APIs.md: chunks 1057-1063 (7) ===


## Structured Output – Developer APIs

# Structured Output – Developer APIs

Source: https://lmstudio.ai/docs/developer/openai-compat/structured-output, retrieved 2026-12-27


## Structured Output

# Structured Output

Enforce LLM response formats using JSON schemas.

You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).


## Structured Output > Start LM Studio as a server

### Start LM Studio as a server

To use LM Studio programmatically from your own code, run LM Studio as a local server.

You can turn on the server from the "Developer" tab in LM Studio, or via the `lms` CLI:

Install `lms` by running `npx lmstudio install-cli`

This will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.


## Structured Output > Structured Output

### Structured Output

The API supports structured JSON outputs through the `/v1/chat/completions` endpoint when given a JSON schema. Doing this will cause the LLM to respond in valid JSON conforming to the schema provided.

It follows the same format as OpenAI's recently announced Structured Output API and is expected to work via the OpenAI client SDKs.

**Example using  curl**

This example demonstrates a structured output request using the `curl` utility.

To run this example on Mac or Linux, use any terminal. On Windows, use Git Bash.

All parameters recognized by `/v1/chat/completions` will be honored, and the JSON schema should be provided in the `json_schema` field of `response_format`.

The JSON object will be provided in `string` form in the typical response field, `choices[0].message.content`, and will need to be parsed into a JSON object.

**Example using  python**

**Important**: Not all models are capable of structured output, particularly LLMs below 7B parameters.

Check the model card README if you are unsure if the model supports structured output.


## Structured Output > Structured output engine

### Structured output engine

- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.
- For `MLX`models: using Outlines.

The MLX implementation is available on Github: lmstudio-ai/mlx-engine.


## Structured Output > Community

### Community

Chat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server.
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 199. `summarize[19].one.joined` · script · completed · 0.1 s

- Started 2026-12-28 23:42:10, ended 2026-12-28 23:42:10

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured Output – Developer APIs … Structured Output > Community (6 sections)",
      "headers": [
        "Structured Output – Developer APIs",
        "Structured Output",
        "Structured Output > Start LM Studio as a server",
        "Structured Output > Structured Output",
        "Structured Output > Structured output engine",
        "Structured Output > Community"
      ],
      "first_chunk": 1057,
      "last_chunk": 1063,
      "chunk_count": 7
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Structured Output – Developer APIs … Structured Output > Community (6 sections)

Nothing on the focus.
```

### 200. `summarize[19].one.overview` · agent · completed · 1.5 s

- Started 2026-12-28 23:42:10, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Structured Output – Developer APIs … Structured Output > Community (6 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 501 tokens in, 93 out, session `flow-synthesize_documents-0a1cdd73/summarize_19`
- Speed: prefill 1,699 tokens/s (0.3 s), generation 85.7 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Structured Output – Developer APIs.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Structured Output – Developer APIs … Structured Output > Community (6 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document covers Structured Output > Community across six sections. It says nothing regarding the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.

## Key points
* The document covers Structured Output > Community across six sections.

## Open questions or gaps
* The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short
The document covers Structured Output > Community across six sections. It says nothing regarding the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.

## Key points
* The document covers Structured Output > Community across six sections.

## Open questions or gaps
* The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 201. `summarize[19].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured Output – Developer APIs.md",
  "overview": "## In short\nThe document covers Structured Output > Community across six sections. It says nothing regarding the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.\n\n## Key points\n* The document covers Structured Output > Community across six sections.\n\n## Open questions or gaps\n* The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## Structured Output – Developer APIs … Structured Output > Community (6 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Structured Output – Developer APIs.md

## In short
The document covers Structured Output > Community across six sections. It says nothing regarding the rules for tool calling prompts for local models or how Qwen, Gemma, and Mistral differ.

## Key points
* The document covers Structured Output > Community across six sections.

## Open questions or gaps
* The document does not address the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.
```

### 202. `summarize[20].one` · flow · completed · 4.2 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:15

Inputs:

```json
{
  "file": "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Structured outputs · Ollama Blog.md

## In short:
The document says nothing on the focus. The document does not address what rules for tool calling prompts hold for local models or how Qwen, Gemma, and Mistral differ.

## Key points:
* Nothing on the focus. [Structured outputs · Ollama Blog … Structured outputs > What’s next?]

## Open questions or gaps:
The document leaves the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral entirely unaddressed.
```

### 203. `summarize[20].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:11 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Structured outputs · Ollama Blog.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Structured outputs · Ollama Blog.md", "total_chunks": 14, "sections": [ { "header": "Structured outputs · Ollama Blog", "first_chunk": 1071, "last_chunk": 1071, "chunk_count": 1 }, { "header": "Structured outputs > December 6, 2024", "first_chunk": 1072, "last_chunk": 1072, "chunk_count": 1 }, { "header": "Structured outputs > December 6, 2024 > Get started", "first_chunk": 1073, "last_chunk": 1073, "chunk_count": 1 }, … |

Result:

```json
{
  "file_path": "local-prompts/Structured outputs · Ollama Blog.md",
  "total_chunks": 14,
  "sections": [
    {
      "header": "Structured outputs · Ollama Blog",
      "first_chunk": 1071,
      "last_chunk": 1071,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > December 6, 2024",
      "first_chunk": 1072,
      "last_chunk": 1072,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > December 6, 2024 > Get started",
      "first_chunk": 1073,
      "last_chunk": 1073,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > December 6, 2024 > Get started > cURL",
      "first_chunk": 1074,
      "last_chunk": 1074,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > December 6, 2024 > Get started > Python",
      "first_chunk": 1075,
      "last_chunk": 1075,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > December 6, 2024 > Get started > JavaScript",
      "first_chunk": 1076,
      "last_chunk": 1076,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > Examples > Data extraction",
      "first_chunk": 1077,
      "last_chunk": 1077,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > Examples > Data extraction > Example output",
      "first_chunk": 1078,
      "last_chunk": 1078,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > Examples > Image description",
      "first_chunk": 1079,
      "last_chunk": 1080,
      "chunk_count": 2
    },
    {
      "header": "Structured outputs > Examples > Image description > Example output",
      "first_chunk": 1081,
      "last_chunk": 1081,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > Examples > Image description > OpenAI compatibility",
      "first_chunk": 1082,
      "last_chunk": 1082,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > Tips",
      "first_chunk": 1083,
      "last_chunk": 1083,
      "chunk_count": 1
    },
    {
      "header": "Structured outputs > What’s next?",
      "first_chunk": 1084,
      "last_chunk": 1084,
      "chunk_count": 1
    }
  ],
  "windows": [
    {
      "title": "Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)",
      "headers": [
        "Structured outputs · Ollama Blog",
        "Structured outputs > December 6, 2024",
        "Structured outputs > December 6, 2024 > Get started",
        "Structured outputs > December 6, 2024 > Get started > cURL",
        "Structured outputs > December 6, 2024 > Get started > Python",
        "Structured outputs > December 6, 2024 > Get started > JavaScript",
        "Structured outputs > Examples > Data extraction",
        "Structured outputs > Examples > Data extraction > Example output",
        "Structured outputs > Examples > Image description",
        "Structured outputs > Examples > Image description > Example output",
        "Structured outp
… (238 more characters)
```

### 204. `summarize[20].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)",
      "headers": [
        "Structured outputs · Ollama Blog",
        "Structured outputs > December 6, 2024",
        "Structured outputs > December 6, 2024 > Get started",
        "Structured outputs > December 6, 2024 > Get started > cURL",
        "Structured outputs > December 6, 2024 > Get started > Python",
        "Structured outputs > December 6, 2024 > Get started > JavaScript",
        "Structured outputs > Examples > Data extraction",
        "Structured outputs > Examples > Data extraction > Example output",
        "Structured outputs > Examples > Image description",
        "Structured outputs > Examples > Image description > Example output",
        "Structured outputs > Examples > Image description > OpenAI compatibility",
        "Structured outputs > Tips",
        "Structured outputs > What’s next?"
      ],
      "first_chunk": 1071,
      "last_chunk": 1084,
      "chunk_count": 14
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)",
    "headers": [
      "Structured outputs · Ollama Blog",
      "Structured outputs > December 6, 2024",
      "Structured outputs > December 6, 2024 > Get started",
      "Structured outputs > December 6, 2024 > Get started > cURL",
      "Structured outputs > December 6, 2024 > Get started > Python",
      "Structured outputs > December 6, 2024 > Get started > JavaScript",
      "Structured outputs > Examples > Data extraction",
      "Structured outputs > Examples > Data extraction > Example output",
      "Structured outputs > Examples > Image description",
      "Structured outputs > Examples > Image description > Example output",
      "Structured outputs > Examples > Image description > OpenAI compatibility",
      "Structured outputs > Tips",
      "Structured outputs > What’s next?"
    ],
    "first_chunk": 1071,
    "last_chunk": 1084,
    "chunk_count": 14
  }
]
```

### 205. `summarize[20].one.parts` · loop · completed · 2.4 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:14

### 206. `summarize[20].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:11, ended 2026-12-28 23:42:11

Inputs:

```json
{
  "first_chunk": 1071,
  "last_chunk": 1084
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:11 | `knowledge_fetch_chunks` | {"first_chunk": 1071, "last_chunk": 1084} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Structured outputs · Ollama Blog.md: chunks 1071-1084 (14) === ## Structured outputs · Ollama Blog # Structured outputs · Ollama Blog Source: https://ollama.com/blog/structured-outputs, retrieved 2026-12-27 ## Structured outputs > December 6, 2024 ## December 6, 2024 Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript… |

Result:

```text
=== local-prompts/Structured outputs · Ollama Blog.md: chunks 1071-1084 (14) ===


## Structured outputs · Ollama Blog

# Structured outputs · Ollama Blog

Source: https://ollama.com/blog/structured-outputs, retrieved 2026-12-27


## Structured outputs > December 6, 2024

## December 6, 2024

Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.

Use cases for structured outputs include:

- Parsing data from documents
- Extracting data from images
- Structuring all language model responses
- More reliability and consistency than JSON mode


## Structured outputs > December 6, 2024 > Get started

### Get started

Download the latest version of Ollama

Upgrade to the latest version of the Ollama Python or JavaScript library:

Python

pip install -U ollama


JavaScript

npm i ollama


To pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.


## Structured outputs > December 6, 2024 > Get started > cURL

#### cURL

curl -X POST http://localhost:11434/api/chat -H "Content-Type: application/json" -d '{
  "model": "llama3.1",
  "messages": [{"role": "user", "content": "Tell me about Canada."}],
  "stream": false,
  "format": {
    "type": "object",
    "properties": {
      "name": {
        "type": "string"
      },
      "capital": {
        "type": "string"
      },
      "languages": {
        "type": "array",
        "items": {
          "type": "string"
        }
      }
    },
    "required": [
      "name",
      "capital", 
      "languages"
    ]
  }
}'


Output

The response is returned in the format defined by the JSON schema in the request.

{
  "capital": "Ottawa",
  "languages": [
    "English",
    "French"
  ],
  "name": "Canada"
}



## Structured outputs > December 6, 2024 > Get started > Python

#### Python

Using the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.

from ollama import chat
from pydantic import BaseModel
class Country(BaseModel):
  name: str
  capital: str
  languages: list[str]
response = chat(
  messages=[
    {
      'role': 'user',
      'content': 'Tell me about Canada.',
    }
  ],
  model='llama3.1',
  format=Country.model_json_schema(),
)
country = Country.model_validate_json(response.message.content)
print(country)


Output

name='Canada' capital='Ottawa' languages=['English', 'French']



## Structured outputs > December 6, 2024 > Get started > JavaScript

#### JavaScript

Using the Ollama JavaScript library, pass in the schema as a JSON object to the `format` parameter as either `object` or use Zod (recommended) to serialize the schema using `zodToJsonSchema()`.

import ollama from 'ollama';
import {
… (5,075 more characters)
```

### 207. `summarize[20].one.parts[0].summary` · agent · completed · 2.0 s

- Started 2026-12-28 23:42:12, ended 2026-12-28 23:42:14

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "section": "Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Structured outputs · Ollama Blog.md: chunks 1071-1084 (14) ===\n\n\n## Structured outputs · Ollama Blog\n\n# Structured outputs · Ollama Blog\n\nSource: https://ollama.com/blog/structured-outputs, retrieved 2026-12-27\n\n\n## Structured outputs > December 6, 2024\n\n## December 6, 2024\n\nOllama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.\n\nUse cases for structured outputs include:\n\n- Parsing data from documents\n- Extracting data from images\n- Structuring all language model responses\n- More reliability and consistency than JSON mode\n\n\n## Structured outputs > December 6, 2024 > Get started\n\n### Get started\n\nDownload the latest version of Ollama\n\nUpgrade to the latest version of the Ollama Python or JavaScript library:\n\nPython\n\npip install -U ollama\n\n\nJavaScript\n\nnpm i ollama\n\n\nTo pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.\n\n\n## Structured outputs > December 6, 2024 > Get started > cURL\n\n#### cURL\n\ncurl -X POST http://localhost:11434/api/chat -H \"Content-Type: application/json\" -d '{\n  \"model\": \"llama3.1\",\n  \"messages\": [{\"role\": \"user\", \"content\": \"Tell me about Canada.\"}],\n  \"stream\": false,\n  \"format\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"name\": {\n        \"type\": \"string\"\n      },\n      \"capital\": {\n        \"type\": \"string\"\n      },\n      \"languages\": {\n        \"type\": \"array\",\n        \"items\": {\n          \"type\": \"string\"\n        }\n      }\n    },\n    \"required\": [\n      \"name\",\n      \"capital\", \n      \"languages\"\n    ]\n  }\n}'\n\n\nOutput\n\nThe response is returned in the format defined by the JSON schema in the request.\n\n{\n  \"capital\": \"Ottawa\",\n  \"languages\": [\n    \"English\",\n    \"French\"\n  ],\n  \"name\": \"Canada\"\n}\n\n\n\n## Structured outputs > December 6, 2024 > Get started > Python\n\n#### Python\n\nUsing the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.\n\nfrom ollama import chat\nfrom pydantic import BaseModel\nclass Country(BaseModel):\n  name: str\n  capital: str\n  languages: list[str]\nresponse = chat(\n  messages=[\n    {\n      'role': 'user',\n      'content': 'Tell me about Canada.',\n    }\n  ],\n  model='llama3.1',\n  format=Country.mode
… (5,800 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,664 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_20/parts_0`
- Speed: prefill 1,405 tokens/s (1.9 s), generation 76.9 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Structured outputs · Ollama Blog.md** (Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Structured outputs · Ollama Blog.md: chunks 1071-1084 (14) ===


## Structured outputs · Ollama Blog

# Structured outputs · Ollama Blog

Source: https://ollama.com/blog/structured-outputs, retrieved 2026-12-27


## Structured outputs > December 6, 2024

## December 6, 2024

Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.

Use cases for structured outputs include:

- Parsing data from documents
- Extracting data from images
- Structuring all language model responses
- More reliability and consistency than JSON mode


## Structured outputs > December 6, 2024 > Get started

### Get started

Download the latest version of Ollama

Upgrade to the latest version of the Ollama Python or JavaScript library:

Python

pip install -U ollama


JavaScript

npm i ollama


To pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.


## Structured outputs > December 6, 2024 > Get started > cURL

#### cURL

curl -X POST http://localhost:11434/api/chat -H "Content-Type: application/json" -d '{
  "model": "llama3.1",
  "messages": [{"role": "user", "content": "Tell me about Canada."}],
  "stream": false,
  "format": {
    "type": "object",
    "properties": {
      "name": {
        "type": "string"
      },
      "capital": {
        "type": "string"
      },
      "languages": {
        "type": "array",
        "items": {
          "type": "string"
        }
      }
    },
    "required": [
      "name",
      "capital", 
      "languages"
    ]
  }
}'


Output

The response is returned in the format defined by the JSON schema in the request.

{
  "capital": "Ottawa",
  "languages": [
    "English",
    "French"
  ],
  "name": "Canada"
}



## Structured outputs > December 6, 2024 > Get started > Python

#### Python

Using the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.

from ollama import chat
from pydantic import BaseModel
class Country(BaseModel):
  name: str
  capital: str
  languages: list[str]
response = chat(
  messages=[
    {
      'role': 'user',
      'content': 'Tell me about Canada.',
    }
  ],
  model='llama3.1',
  format=Country.model_json_schema(),
)
country = Country.model_validate_json(response.message.content)
print(country)


Output

name='Canada' capital='Ottawa' languages=['English', 'French']



## Structured outputs > December 6, 2024 > Get started > JavaScript

#### JavaScript

Using the Ollama JavaScript library, pass in the schema as a JSON object to the `format` parameter as either `object` or use Zod (recommended) to serialize the schema using `zodToJsonSchema()`.

import ollama from 'ollama';
import { z } from 'zod';
import { zodToJsonSchema } from 'zod-to-json-schema';
const Country = z.object({
    name: z.string(),
    capital: z.string(), 
    languages: z.array(z.string()),
});
const response = await ollama.chat({
    model: 'llama3.1',
    messages: [{ role: 'user', content: 'Tell me about Canada.' }],
    format: zodToJsonSchema(Country),
});
const country = Country.parse(JSON.parse(response.message.content));
console.log(country);


Output

{
  name: "Canada",
  capital: "Ottawa",
  languages: [ "English", "French" ],
}



## Structured outputs > Examples > Data extraction

### Data extraction

To extract structured data from text, define a schema to represent information. The model then extracts the information and returns the data in the defined schema as JSON:

from ollama import chat
from pydantic import BaseModel
class Pet(BaseModel):
  name: str
  animal: str
  age: int
  color: str | None
  favorite_toy: str | None
class PetList(BaseModel):
  pets: list[Pet]
response = chat(
  messages=[
    {
      'role': 'user',
      'content': '''
        I have two pets.
        A cat named Luna who is 5 years old and loves playing with yarn. She has grey fur.
        I also have a 2 year old black cat named Loki who loves tennis balls.
      ''',
    }
  ],
  model='llama3.1',
  format=PetList.model_json_schema(),
)
pets = PetList.model_validate_json(response.message.content)
print(pets)



## Structured outputs > Examples > Data extraction > Example output

#### Example output

pets=[
  Pet(name='Luna', animal='cat', age=5, color='grey', favorite_toy='yarn'), 
  Pet(name='Loki', animal='cat', age=2, color='black', favorite_toy='tennis balls')
]



## Structured outputs > Examples > Image description

### Image description

Structured outputs can also be used with vision models. For example, the following code uses `llama3.2-vision` to describe the following image and returns a structured output:

from ollama import chat
from pydantic import BaseModel
class Object(BaseModel):
  name: str
  confidence: float
  attributes: str 
class ImageDescription(Ba
… (2,996 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 208. `summarize[20].one.joined` · script · completed · 0.1 s

- Started 2026-12-28 23:42:14, ended 2026-12-28 23:42:14

Inputs:

```json
{
  "windows": [
    {
      "title": "Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)",
      "headers": [
        "Structured outputs · Ollama Blog",
        "Structured outputs > December 6, 2024",
        "Structured outputs > December 6, 2024 > Get started",
        "Structured outputs > December 6, 2024 > Get started > cURL",
        "Structured outputs > December 6, 2024 > Get started > Python",
        "Structured outputs > December 6, 2024 > Get started > JavaScript",
        "Structured outputs > Examples > Data extraction",
        "Structured outputs > Examples > Data extraction > Example output",
        "Structured outputs > Examples > Image description",
        "Structured outputs > Examples > Image description > Example output",
        "Structured outputs > Examples > Image description > OpenAI compatibility",
        "Structured outputs > Tips",
        "Structured outputs > What’s next?"
      ],
      "first_chunk": 1071,
      "last_chunk": 1084,
      "chunk_count": 14
    }
  ],
  "summaries": [
    "Nothing on the focus."
  ]
}
```

Result:

```text
## Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)

Nothing on the focus.
```

### 209. `summarize[20].one.overview` · agent · completed · 1.6 s

- Started 2026-12-28 23:42:14, ended 2026-12-28 23:42:15

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 508 tokens in, 105 out, session `flow-synthesize_documents-0a1cdd73/summarize_20`
- Speed: prefill 1,713 tokens/s (0.3 s), generation 84.4 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Structured outputs · Ollama Blog.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short:
The document says nothing on the focus. The document does not address what rules for tool calling prompts hold for local models or how Qwen, Gemma, and Mistral differ.

## Key points:
* Nothing on the focus. [Structured outputs · Ollama Blog … Structured outputs > What’s next?]

## Open questions or gaps:
The document leaves the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral entirely unaddressed.
```

Result:

```text
## In short:
The document says nothing on the focus. The document does not address what rules for tool calling prompts hold for local models or how Qwen, Gemma, and Mistral differ.

## Key points:
* Nothing on the focus. [Structured outputs · Ollama Blog … Structured outputs > What’s next?]

## Open questions or gaps:
The document leaves the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral entirely unaddressed.
```

### 210. `summarize[20].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:15

Inputs:

```json
{
  "document": "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
  "overview": "## In short:\nThe document says nothing on the focus. The document does not address what rules for tool calling prompts hold for local models or how Qwen, Gemma, and Mistral differ.\n\n## Key points:\n* Nothing on the focus. [Structured outputs · Ollama Blog … Structured outputs > What’s next?]\n\n## Open questions or gaps:\nThe document leaves the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral entirely unaddressed.",
  "with_parts": false,
  "parts": "## Structured outputs · Ollama Blog … Structured outputs > What’s next? (13 sections)\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/Structured outputs · Ollama Blog.md

## In short:
The document says nothing on the focus. The document does not address what rules for tool calling prompts hold for local models or how Qwen, Gemma, and Mistral differ.

## Key points:
* Nothing on the focus. [Structured outputs · Ollama Blog … Structured outputs > What’s next?]

## Open questions or gaps:
The document leaves the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral entirely unaddressed.
```

### 211. `summarize[21].one` · flow · completed · 13.5 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "file": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md

## In short:
The document states that for local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts to avoid "format drift" and "context poisoning." To ensure stability in longer conversations, developers should own the parser layer and use a "format-per-family" approach that re-serializes all historical tool calls into the current model's native format. While the text specifies that Qwen uses a `<tool_call>` format (XML or JSON with `"name"` and `"arguments"` keys), it does not detail the specific formats for Mistral or Gemma.

## Key points:
* For local models, using their native tool calling format is more effective than forcing custom formats via system prompts because the training signal is stronger than instructions [Layer 3: The Prompt Builder (Where the Magic Happens) / In short].
* Forcing a custom format can cause "format drift" or "context poisoning," where the model mimics tool calls and results as pure text instead of executing tools [In short].
* A "format-per-family" approach is required, where the parser layer re-serializes all historical tool calls into the model's native format to provide stable in-context examples [Layer 3: The Prompt Builder (Where the Magic Happens)].
* Qwen uses a `<tool_call>` format, specifically described as XML with `"name"` and `"arguments"` keys or as a JSON format [In short / Layer 3: The Prompt Builder (Where the Magic Happens)].
* Mistral is a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed [In short].

## Open questions or gaps:
* The document does not provide the specific tool calling formats for Mistral or Gemma.
```

### 212. `summarize[21].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:15

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:15 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We … | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md", "total_chunks": 28, "sections": [ { "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.", "first_chunk": 1085, "last_chunk": 1085, "chunk_count": 1 }, { "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM … |

Result:

```json
{
  "file_path": "local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "total_chunks": 28,
  "sections": [
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
      "first_chunk": 1085,
      "last_chunk": 1085,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation",
      "first_chunk": 1086,
      "last_chunk": 1086,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About",
      "first_chunk": 1087,
      "last_chunk": 1087,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift",
      "first_chunk": 1088,
      "last_chunk": 1088,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning",
      "first_chunk": 1089,
      "last_chunk": 1089,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 3: The Model Switch Nightmare",
      "first_chunk": 1090,
      "last_chunk": 1090,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Reverse-Engineered Each Model's Native Format",
      "first_chunk": 1091,
      "last_chunk": 1091,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Easy Way: Read the Chat Template",
      "first_chunk": 1092,
      "last_chunk": 1092,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Fun Way: Let the Model Tell You",
      "first_chunk": 1093,
      "last_chunk": 1093,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Key Insight: Stop Fighting, Start Adapting",
      "first_chunk": 1094,
      "last_chunk": 1094,
      "chunk_count": 1
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Architecture",
      "first_chunk": 1095,
      "last_chunk": 1096,
      "chunk_count": 2
    },
    {
      "header": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 2: Family-Specific Parsers",
      "first_chunk": 1097,
      "last_chunk": 1
… (6,202 more characters)
```

### 213. `summarize[21].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:15

Inputs:

```json
{
  "windows": [
    {
      "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)",
      "headers": [
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 3: The Model Switch Nightmare",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Reverse-Engineered Each Model's Native Format",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Easy Way: Read the Chat Template",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Fun Way: Let the Model Tell You",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Key Insight: Stop Fighting, Start Adapting",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Architecture",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 2: Family-Specific Parsers",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn"
      ],
      "first_chunk": 1085,
      "last_chunk": 1099,
      "chunk_count": 15
    },
    {
      "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)",
      "headers": [
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Why Frameworks Like LangChain/LangGraph Can't Do This",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The API Comfort Zone",
        "Tool Calling Breaks A
… (844 more characters)
```

Result:

```json
[
  {
    "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)",
    "headers": [
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 3: The Model Switch Nightmare",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Reverse-Engineered Each Model's Native Format",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Easy Way: Read the Chat Template",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Fun Way: Let the Model Tell You",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Key Insight: Stop Fighting, Start Adapting",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Architecture",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 2: Family-Specific Parsers",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn"
    ],
    "first_chunk": 1085,
    "last_chunk": 1099,
    "chunk_count": 15
  },
  {
    "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)",
    "headers": [
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Why Frameworks Like LangChain/LangGraph Can't Do This",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The API Comfort Zone",
      "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. 
… (749 more characters)
```

### 214. `summarize[21].one.parts` · loop · completed · 8.1 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:24

### 215. `summarize[21].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:15, ended 2026-12-28 23:42:16

Inputs:

```json
{
  "first_chunk": 1085,
  "last_chunk": 1099
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:15 | `knowledge_fetch_chunks` | {"first_chunk": 1085, "last_chunk": 1099} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1085-1099 (15) === ## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. # Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. Source: https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf, retrieved 2026-12-27… |

Result:

```text
=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1085-1099 (15) ===


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

Source: https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf, retrieved 2026-12-27


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

TL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About

## The Problem Nobody Talks About

If you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:

Every LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift

## Problem 1: Format Drift

You define a nice clean tool calling format in your system prompt. Tell the model "call tools like this: [TOOL: name, ARGS: {...}]". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:

<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>        


      Wait, you never told it to do that. But that's the format it was trained on (if it's a Qwen model). The training signal is stronger than your system prompt. Always.



## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning

## Problem 2: Context Poisoning

This one is more insidious. As the conversation grows, the context fills up with tool calls and their results. The model starts treating these as examples of how to call tools. But here's the catch — it doesn't actually call the tool. It just outputs tex
… (7,607 more characters)
```

### 216. `summarize[21].one.parts[0].summary` · agent · completed · 4.3 s

- Started 2026-12-28 23:42:16, ended 2026-12-28 23:42:20

Inputs:

```json
{
  "document": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "section": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1085-1099 (15) ===\n\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.\n\n# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.\n\nSource: https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf, retrieved 2026-12-27\n\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation\n\n## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation\n\nTL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.\n\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About\n\n## The Problem Nobody Talks About\n\nIf you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:\n\nEvery LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.\n\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift\n\n## Problem 1: Format Drift\n\nYou define a nice clean tool calling format in your system prompt. Tell the model \"call tools like this: [TOOL: name, ARGS: {...}]\". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:\n\n<tool_call>\n{\"name\": \"read_file\", \"arguments\": {\"path\": \"src/main.ts\"}}\n</tool_call>        \n\n\n      Wait, you never told it t
… (8,505 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,154 tokens in, 146 out, session `flow-synthesize_documents-0a1cdd73/summarize_21/parts_0`
- Speed: prefill 1,361 tokens/s (2.3 s), generation 76.9 tokens/s (1.9 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md** (Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1085-1099 (15) ===


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

Source: https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf, retrieved 2026-12-27


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

TL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About

## The Problem Nobody Talks About

If you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:

Every LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift

## Problem 1: Format Drift

You define a nice clean tool calling format in your system prompt. Tell the model "call tools like this: [TOOL: name, ARGS: {...}]". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:

<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>        


      Wait, you never told it to do that. But that's the format it was trained on (if it's a Qwen model). The training signal is stronger than your system prompt. Always.



## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning

## Problem 2: Context Poisoning

This one is more insidious. As the conversation grows, the context fills up with tool calls and their results. The model starts treating these as examples of how to call tools. But here's the catch — it doesn't actually call the tool. It just outputs text that looks like a tool call and then makes up a result.

We saw this constantly with Qwen3. After ~20 turns, instead of actually calling read_file, it would output:

Let me read that file for you.
<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>
The file contains the following:
// ... (hallucinated content) ...        


      It was mimicking the entire pattern — tool call + result — as pure text. No tool was ever executed.



## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 3: The Model Switch Nightmare

## Problem 3: The Model Switch Nightmare

Now imagine you start a conversation with GPT, use it for 10 turns with tool calls, and then switch to Qwen. Qwen now sees a context full of Harmony-format tool calls like:

<|channel|>commentary to=read_file <|constrain|>json<|message|>{"target_file":"src/main.ts"}
Tool Result: {"content": "..."}        


      Qwen has no idea what <|channel|> tokens are. It was trained on <tool_call> XML. So it either:



## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Reverse-Engineered Each Model's Native Format

## How We Reverse-Engineered Each Model's Native Format

Before explaining the solution, let's talk about how we figured out what each model actually wants.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Easy Way: Read the Chat Template

## The Easy Way: Read the Chat Template

Every model on HuggingFace ships with a Jinja2 chat template (in tokenizer_config.json). This template literally spells out the exact tokens the model was trained to produce for tool calls.

For example, Kimi K2's template shows:

`<|tool_call_begin|>functions.{name}:{idx}<|tool_call_argument_begin|>{json}<|tool_call_end|>        `

      Nemotro
… (5,728 more characters)
```

Answer:

```text
* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause "format drift."
* Forcing a custom format can lead to "context poisoning," where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.
* Qwen uses a `<tool_call>` XML format with `"name"` and `"arguments"` keys.
* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.
* Gemma is not mentioned in the text.
```

Result:

```text
* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause "format drift."
* Forcing a custom format can lead to "context poisoning," where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.
* Qwen uses a `<tool_call>` XML format with `"name"` and `"arguments"` keys.
* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.
* Gemma is not mentioned in the text.
```

### 217. `summarize[21].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:20, ended 2026-12-28 23:42:20

Inputs:

```json
{
  "first_chunk": 1100,
  "last_chunk": 1112
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:20 | `knowledge_fetch_chunks` | {"first_chunk": 1100, "last_chunk": 1112} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1100-1112 (13) === ## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) ## Layer 3: The Prompt Builder (Where the Magic Happens) Here's the actual code that builds LLM context. Notice how the family parameter drives parser selection: d… |

Result:

```text
=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1100-1112 (13) ===


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)

## Layer 3: The Prompt Builder (Where the Magic Happens)

Here's the actual code that builds LLM context. Notice how the family parameter drives parser selection:

def build_llm_context(
    self,
    chat: Dict[str, Any],
    new_message: str,
    user_context: List[Dict[str, Any]],
    system_prompt: str,
    family: str = "default",    # <-- THIS is the key parameter
    set_id: str = "default",
    version: Optional[str] = None,
) -> tuple[List[Dict[str, str]], int]:
    # Get parser for CURRENT family
    parser = get_parser_for_request(set_id, family, version, "agent")
    messages = [{"role": "system", "content": system_prompt}]
    tool_call_counter = 1
    for turn in chat.get("turns", []):
        messages.append({"role": "user", "content": turn["userMessage"]})
        assistant_msg = turn.get("assistantMessage", "")
        # Re-serialize ALL tool calls using the CURRENT model's parser
        tool_summary, tool_call_counter = self._summarize_tools(
            turn.get("toolCalls", []),
            parser=parser,               # <-- current family's parser
            start_counter=tool_call_counter,
        )
        if tool_summary:
            assistant_msg = f"{tool_summary}\n\n{assistant_msg}"
        messages.append({"role": "assistant", "content": assistant_msg})
    messages.append({"role": "user", "content": new_message})
    return messages, tool_call_counter        


      And _summarize_tools calls parser.serialize_tool_call() for each tool call in history:


def _summarize_tools(self, tool_calls, parser=None, start_counter=1):
    summaries = []
    counter = start_counter
    for tool in tool_calls:
        tool_name = tool.get("tool", "")
        args = tool.get("args", {})
        result = tool.get("result")
        error = tool.get("error")
        tc_id = f"tc{counter}"
        # Serialize using the current model's native format
        summary = parser.serialize_tool_call(
            tool_name, args, result, error, tool_call_id=tc_id
        )
        summaries.append(summary)
        counter += 1
    return "\n\n".join(summaries), counter        


      ## Walkthrough: Switching Models Mid-Conversation


Let's trace through a concrete scenario.

Turn 1-5: User is chatting with GPT (Harmony format)

The user asks GPT to read a file. GPT outputs:

`<|channel|>commentary to=read_file <|constrain|>json<|message|>{"target_file":"src/main.ts"}        `

      Our HarmonyParser.parse() extracts {tool: "read_file", args: {target_file: "src/main.ts"}}. The tool executes. The canonical result is stored:


{
  "tool": "read_file",
  "args": {"target_file": "src/main.ts"},
  "result": {"content": "import { createApp } from 'vue'..."}
}
… (5,168 more characters)
```

### 218. `summarize[21].one.parts[1].summary` · agent · completed · 3.7 s

- Started 2026-12-28 23:42:20, ended 2026-12-28 23:42:24

Inputs:

```json
{
  "document": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "section": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1100-1112 (13) ===\n\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)\n\n## Layer 3: The Prompt Builder (Where the Magic Happens)\n\nHere's the actual code that builds LLM context. Notice how the family parameter drives parser selection:\n\ndef build_llm_context(\n    self,\n    chat: Dict[str, Any],\n    new_message: str,\n    user_context: List[Dict[str, Any]],\n    system_prompt: str,\n    family: str = \"default\",    # <-- THIS is the key parameter\n    set_id: str = \"default\",\n    version: Optional[str] = None,\n) -> tuple[List[Dict[str, str]], int]:\n    # Get parser for CURRENT family\n    parser = get_parser_for_request(set_id, family, version, \"agent\")\n    messages = [{\"role\": \"system\", \"content\": system_prompt}]\n    tool_call_counter = 1\n    for turn in chat.get(\"turns\", []):\n        messages.append({\"role\": \"user\", \"content\": turn[\"userMessage\"]})\n        assistant_msg = turn.get(\"assistantMessage\", \"\")\n        # Re-serialize ALL tool calls using the CURRENT model's parser\n        tool_summary, tool_call_counter = self._summarize_tools(\n            turn.get(\"toolCalls\", []),\n            parser=parser,               # <-- current family's parser\n            start_counter=tool_call_counter,\n        )\n        if tool_summary:\n            assistant_msg = f\"{tool_summary}\\n\\n{assistant_msg}\"\n        messages.append({\"role\": \"assistant\", \"content\": assistant_msg})\n    messages.append({\"role\": \"user\", \"content\": new_message})\n    return messages, tool_call_counter        \n\n\n      And _summarize_tools calls parser.serialize_tool_call() for each tool call in history:\n\n\ndef _summarize_tools(self, tool_calls, parser=None, start_counter=1):\n    summaries = []\n    counter = start_counter\n    for tool in tool_calls:\n        tool_name = tool.get(\"tool\", \"\")\n        args = tool.get(\"args\", {})\n        result = tool.get(\"result\")\n        error = tool.get(\"error\")\n        tc_id = f\"tc{counter}\"\n        # Serialize using the current model's native format\n        summary = parser.serialize_tool_call(\n            tool_name, args, result, error, tool_call_id=tc_id\n        )\n        summaries.append(summar
… (5,991 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 2,583 tokens in, 145 out, session `flow-synthesize_documents-0a1cdd73/summarize_21/parts_1`
- Speed: prefill 1,461 tokens/s (1.8 s), generation 79.9 tokens/s (1.8 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md** (Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md: chunks 1100-1112 (13) ===


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)

## Layer 3: The Prompt Builder (Where the Magic Happens)

Here's the actual code that builds LLM context. Notice how the family parameter drives parser selection:

def build_llm_context(
    self,
    chat: Dict[str, Any],
    new_message: str,
    user_context: List[Dict[str, Any]],
    system_prompt: str,
    family: str = "default",    # <-- THIS is the key parameter
    set_id: str = "default",
    version: Optional[str] = None,
) -> tuple[List[Dict[str, str]], int]:
    # Get parser for CURRENT family
    parser = get_parser_for_request(set_id, family, version, "agent")
    messages = [{"role": "system", "content": system_prompt}]
    tool_call_counter = 1
    for turn in chat.get("turns", []):
        messages.append({"role": "user", "content": turn["userMessage"]})
        assistant_msg = turn.get("assistantMessage", "")
        # Re-serialize ALL tool calls using the CURRENT model's parser
        tool_summary, tool_call_counter = self._summarize_tools(
            turn.get("toolCalls", []),
            parser=parser,               # <-- current family's parser
            start_counter=tool_call_counter,
        )
        if tool_summary:
            assistant_msg = f"{tool_summary}\n\n{assistant_msg}"
        messages.append({"role": "assistant", "content": assistant_msg})
    messages.append({"role": "user", "content": new_message})
    return messages, tool_call_counter        


      And _summarize_tools calls parser.serialize_tool_call() for each tool call in history:


def _summarize_tools(self, tool_calls, parser=None, start_counter=1):
    summaries = []
    counter = start_counter
    for tool in tool_calls:
        tool_name = tool.get("tool", "")
        args = tool.get("args", {})
        result = tool.get("result")
        error = tool.get("error")
        tc_id = f"tc{counter}"
        # Serialize using the current model's native format
        summary = parser.serialize_tool_call(
            tool_name, args, result, error, tool_call_id=tc_id
        )
        summaries.append(summary)
        counter += 1
    return "\n\n".join(summaries), counter        


      ## Walkthrough: Switching Models Mid-Conversation


Let's trace through a concrete scenario.

Turn 1-5: User is chatting with GPT (Harmony format)

The user asks GPT to read a file. GPT outputs:

`<|channel|>commentary to=read_file <|constrain|>json<|message|>{"target_file":"src/main.ts"}        `

      Our HarmonyParser.parse() extracts {tool: "read_file", args: {target_file: "src/main.ts"}}. The tool executes. The canonical result is stored:


{
  "tool": "read_file",
  "args": {"target_file": "src/main.ts"},
  "result": {"content": "import { createApp } from 'vue'..."}
}        


      Turn 6: User switches to Qwen


The user changes their model dropdown from GPT to Qwen and sends a new message.

Now build_llm_context(family="qwen") is called. The system:

What Qwen sees: A context where every previous tool call is in its native <tool_call> format. It has no idea a different model produced them. It sees familiar patterns and follows them perfectly.

Turn 10: User switches to Kimi

Same thing happens again. Now KimiParser.serialize_tool_call() re-writes everything:

<|tool_calls_section_begin|>
<|tool_call_begin|>functions.read_file:0<|tool_call_argument_begin|>{"target_file":"src/main.ts"}<|tool_call_end|>
<|tool_calls_section_end|>
Tool Result: {"content": "import { createApp } from 'vue'..."}        


      Kimi sees its own special tokens. Tool calling continues without a hitch.



## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Why Frameworks Like LangChain/LangGraph Can't Do This

## Why Frameworks Like LangChain/LangGraph Can't Do This

Popular agent frameworks (LangChain, LangGraph, CrewAI, etc.) have a fundamental limitation here. They treat tool calling as a solved, opaque abstraction layer — and that works fine until you need model flexibility.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The API Comfort Zone

## The API Comfort Zone

When you use OpenAI or Anthropic APIs, the provider handles native tool calling on their server side. You send a function definition, the API returns structured tool calls. The framework never touches the format. Life is good.


## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Where It Breaks

## Where It Breaks

When you run local models (Ollama, LM Studio, vLLM), these frameworks typically do
… (3,335 more characters)
```

Answer:

```text
- For local models, tool calling requires owning the parser layer and using a "format-per-family" approach to ensure history is re-serialized into the model's native format.
- Re-serializing all historical tool calls using the current model's native parser prevents format drift and allows longer conversations to become more stable by providing in-context examples of the correct format.
- Qwen uses the `<tool_call>` JSON format (e.g., Qwen 2.5, Qwen 3, QwQ).
- Gemma is not mentioned in the text regarding its specific tool calling format.
- Mistral is not mentioned in the text regarding its specific tool calling format.
```

Result:

```text
- For local models, tool calling requires owning the parser layer and using a "format-per-family" approach to ensure history is re-serialized into the model's native format.
- Re-serializing all historical tool calls using the current model's native parser prevents format drift and allows longer conversations to become more stable by providing in-context examples of the correct format.
- Qwen uses the `<tool_call>` JSON format (e.g., Qwen 2.5, Qwen 3, QwQ).
- Gemma is not mentioned in the text regarding its specific tool calling format.
- Mistral is not mentioned in the text regarding its specific tool calling format.
```

### 219. `summarize[21].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:42:24, ended 2026-12-28 23:42:24

Inputs:

```json
{
  "windows": [
    {
      "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)",
      "headers": [
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Problem Nobody Talks About",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 1: Format Drift",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 2: Context Poisoning",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Problem 3: The Model Switch Nightmare",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > How We Reverse-Engineered Each Model's Native Format",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Easy Way: Read the Chat Template",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Fun Way: Let the Model Tell You",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Key Insight: Stop Fighting, Start Adapting",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The Architecture",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 2: Family-Specific Parsers",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn"
      ],
      "first_chunk": 1085,
      "last_chunk": 1099,
      "chunk_count": 15
    },
    {
      "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)",
      "headers": [
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens)",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Why Frameworks Like LangChain/LangGraph Can't Do This",
        "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > The API Comfort Zone",
        "Tool Calling Breaks A
… (2,210 more characters)
```

Result:

```text
## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)

* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause "format drift."
* Forcing a custom format can lead to "context poisoning," where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.
* Qwen uses a `<tool_call>` XML format with `"name"` and `"arguments"` keys.
* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.
* Gemma is not mentioned in the text.

## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)

- For local models, tool calling requires owning the parser layer and using a "format-per-family" approach to ensure history is re-serialized into the model's native format.
- Re-serializing all historical tool calls using the current model's native parser prevents format drift and allows longer conversations to become more stable by providing in-context examples of the correct format.
- Qwen uses the `<tool_call>` JSON format (e.g., Qwen 2.5, Qwen 3, QwQ).
- Gemma is not mentioned in the text regarding its specific tool calling format.
- Mistral is not mentioned in the text regarding its specific tool calling format.
```

### 220. `summarize[21].one.overview` · agent · completed · 5.3 s

- Started 2026-12-28 23:42:24, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "document": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)\n\n* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause \"format drift.\"\n* Forcing a custom format can lead to \"context poisoning,\" where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.\n* Qwen uses a `<tool_call>` XML format with `\"name\"` and `\"arguments\"` keys.\n* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.\n* Gemma is not mentioned in the text.\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)\n\n- For local models, tool calling requires owning the parser layer and using a \"format-per-family\" approach to ensure history is re-serialized into the model's native format.\n- Re-serializing all historical tool calls using the current model's native parser prevents format drift and allows longer conversations to become more stable by providing in-context examples of the correct format.\n- Qwen uses the `<tool_call>` JSON format (e.g., Qwen 2.5, Qwen 3, QwQ).\n- Gemma is not mentioned in the text regarding its specific tool calling format.\n- Mistral is not mentioned in the text regarding its specific tool calling format."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 901 tokens in, 379 out, session `flow-synthesize_documents-0a1cdd73/summarize_21`
- Speed: prefill 1,536 tokens/s (0.6 s), generation 82.3 tokens/s (4.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)

* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause "format drift."
* Forcing a custom format can lead to "context poisoning," where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.
* Qwen uses a `<tool_call>` XML format with `"name"` and `"arguments"` keys.
* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.
* Gemma is not mentioned in the text.

## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prompt Builder (Where the Magic Happens) … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Key Takeaways (9 sections)

- For local models, tool calling requires owning the parser layer and using a "format-per-family" approach to ensure history is re-serialized into the model's native format.
- Re-serializing all historical tool calls using the current model's native parser prevents format drift and allows longer conversations to become more stable by providing in-context examples of the correct format.
- Qwen uses the `<tool_call>` JSON format (e.g., Qwen 2.5, Qwen 3, QwQ).
- Gemma is not mentioned in the text regarding its specific tool calling format.
- Mistral is not mentioned in the text regarding its specific tool calling format.
</external_data>
```

Answer:

```text
## In short:
The document states that for local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts to avoid "format drift" and "context poisoning." To ensure stability in longer conversations, developers should own the parser layer and use a "format-per-family" approach that re-serializes all historical tool calls into the current model's native format. While the text specifies that Qwen uses a `<tool_call>` format (XML or JSON with `"name"` and `"arguments"` keys), it does not detail the specific formats for Mistral or Gemma.

## Key points:
* For local models, using their native tool calling format is more effective than forcing custom formats via system prompts because the training signal is stronger than instructions [Layer 3: The Prompt Builder (Where the Magic Happens) / In short].
* Forcing a custom format can cause "format drift" or "context poisoning," where the model mimics tool calls and results as pure text instead of executing tools [In short].
* A "format-per-family" approach is required, where the parser layer re-serializes all historical tool calls into the model's native format to provide stable in-context examples [Layer 3: The Prompt Builder (Where the Magic Happens)].
* Qwen uses a `<tool_call>` format, specifically described as XML with `"name"` and `"arguments"` keys or as a JSON format [In short / Layer 3: The Prompt Builder (Where the Magic Happens)].
* Mistral is a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed [In short].

## Open questions or gaps:
* The document does not provide the specific tool calling formats for Mistral or Gemma.
```

Result:

```text
## In short:
The document states that for local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts to avoid "format drift" and "context poisoning." To ensure stability in longer conversations, developers should own the parser layer and use a "format-per-family" approach that re-serializes all historical tool calls into the current model's native format. While the text specifies that Qwen uses a `<tool_call>` format (XML or JSON with `"name"` and `"arguments"` keys), it does not detail the specific formats for Mistral or Gemma.

## Key points:
* For local models, using their native tool calling format is more effective than forcing custom formats via system prompts because the training signal is stronger than instructions [Layer 3: The Prompt Builder (Where the Magic Happens) / In short].
* Forcing a custom format can cause "format drift" or "context poisoning," where the model mimics tool calls and results as pure text instead of executing tools [In short].
* A "format-per-family" approach is required, where the parser layer re-serializes all historical tool calls into the model's native format to provide stable in-context examples [Layer 3: The Prompt Builder (Where the Magic Happens)].
* Qwen uses a `<tool_call>` format, specifically described as XML with `"name"` and `"arguments"` keys or as a JSON format [In short / Layer 3: The Prompt Builder (Where the Magic Happens)].
* Mistral is a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed [In short].

## Open questions or gaps:
* The document does not provide the specific tool calling formats for Mistral or Gemma.
```

### 221. `summarize[21].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "document": "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "overview": "## In short:\nThe document states that for local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts to avoid \"format drift\" and \"context poisoning.\" To ensure stability in longer conversations, developers should own the parser layer and use a \"format-per-family\" approach that re-serializes all historical tool calls into the current model's native format. While the text specifies that Qwen uses a `<tool_call>` format (XML or JSON with `\"name\"` and `\"arguments\"` keys), it does not detail the specific formats for Mistral or Gemma.\n\n## Key points:\n* For local models, using their native tool calling format is more effective than forcing custom formats via system prompts because the training signal is stronger than instructions [Layer 3: The Prompt Builder (Where the Magic Happens) / In short].\n* Forcing a custom format can cause \"format drift\" or \"context poisoning,\" where the model mimics tool calls and results as pure text instead of executing tools [In short].\n* A \"format-per-family\" approach is required, where the parser layer re-serializes all historical tool calls into the model's native format to provide stable in-context examples [Layer 3: The Prompt Builder (Where the Magic Happens)].\n* Qwen uses a `<tool_call>` format, specifically described as XML with `\"name\"` and `\"arguments\"` keys or as a JSON format [In short / Layer 3: The Prompt Builder (Where the Magic Happens)].\n* Mistral is a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed [In short].\n\n## Open questions or gaps:\n* The document does not provide the specific tool calling formats for Mistral or Gemma.",
  "with_parts": false,
  "parts": "## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. … Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Recommended by LinkedIn (13 sections)\n\n* For local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions and will eventually cause \"format drift.\"\n* Forcing a custom format can lead to \"context poisoning,\" where the model begins mimicking the pattern of tool calls and results as pure text without actually executing any tools.\n* Qwen uses a `<tool_call>` XML format with `\"name\"` and `\"arguments\"` keys.\n* Mistral is mentioned as a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed in the text.\n* Gemma is not mentioned in the text.\n\n## Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. > Layer 3: The Prom
… (797 more characters)
```

Result:

```text
# knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md

## In short:
The document states that for local models, the most effective rule is to use their native tool calling format rather than forcing a custom format via system prompts to avoid "format drift" and "context poisoning." To ensure stability in longer conversations, developers should own the parser layer and use a "format-per-family" approach that re-serializes all historical tool calls into the current model's native format. While the text specifies that Qwen uses a `<tool_call>` format (XML or JSON with `"name"` and `"arguments"` keys), it does not detail the specific formats for Mistral or Gemma.

## Key points:
* For local models, using their native tool calling format is more effective than forcing custom formats via system prompts because the training signal is stronger than instructions [Layer 3: The Prompt Builder (Where the Magic Happens) / In short].
* Forcing a custom format can cause "format drift" or "context poisoning," where the model mimics tool calls and results as pure text instead of executing tools [In short].
* A "format-per-family" approach is required, where the parser layer re-serializes all historical tool calls into the model's native format to provide stable in-context examples [Layer 3: The Prompt Builder (Where the Magic Happens)].
* Qwen uses a `<tool_call>` format, specifically described as XML with `"name"` and `"arguments"` keys or as a JSON format [In short / Layer 3: The Prompt Builder (Where the Magic Happens)].
* Mistral is a base model family that shares tool calling formats with its fine-tunes, but its specific format is not detailed [In short].

## Open questions or gaps:
* The document does not provide the specific tool calling formats for Mistral or Gemma.
```

### 222. `summarize[22].one` · flow · completed · 12.4 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "file": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md

## In short

The document provides specific rules for tool calling prompts for the Mistral 7B function calling model, such as wrapping function descriptions in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers at the start of the sequence. It specifies that function metadata must be a JSON object string and that the model should respond with a JSON object containing `"function"` and `"arguments"`. The document says nothing regarding the rules for local models in general or how Qwen, Gemma, and Mistral differ.

## Key points

* Function descriptions for Mistral 7B must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers [Function Calling Mistral 7B > Inference].
* The function block must be placed at the very start of the sequence, before the `[INST]` instruction marker [Function Calling Mistral 7B > Inference].
* The function block can be positioned either before or after the system message block [Function Calling Mistral 7B > Inference].
* Function metadata must be a string representation of a JSON object [Function Calling Mistral 7B > Inference].
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"` [Function Calling Mistral 7B > Inference].
* Standard instruction following for Mistral-7B-Instruct-v0.1 requires prompts to be surrounded by `[INST]` and `[/INST]` tokens [Function Calling Mistral 7B > Inference].

## Open questions or gaps

The document does not address the rules for tool calling prompts for other local models, nor does it provide any information regarding the differences between Qwen, Gemma, and Mistral.
```

### 223. `summarize[22].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:29 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md", "max_chu… | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md", "total_chunks": 32, "sections": [ { "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face", "first_chunk": 1113, "last_chunk": 1113, "chunk_count": 1 }, { "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs", "first_chunk": 1114, "last_chunk": 1114, "chunk_count": 1 }, {… |

Result:

```json
{
  "file_path": "local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "total_chunks": 32,
  "sections": [
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
      "first_chunk": 1113,
      "last_chunk": 1113,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs",
      "first_chunk": 1114,
      "last_chunk": 1114,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
      "first_chunk": 1115,
      "last_chunk": 1115,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference",
      "first_chunk": 1116,
      "last_chunk": 1116,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
      "first_chunk": 1117,
      "last_chunk": 1117,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
      "first_chunk": 1118,
      "last_chunk": 1118,
      "chunk_count": 1
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
      "first_chunk": 1119,
      "last_chunk": 1123,
      "chunk_count": 5
    },
    {
      "header": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > You need to agree to share your Hugging Face information to access this model",
      "first_chunk": 1124,
      "last_chunk": 1124,
      "chunk_count": 1
    },
    {
      "header": "Function Calling Mistral 7B",
      "first_chunk": 1125,
      "last_chunk": 1126,
      "chunk_count": 2
    },
    {
      "header": "Function Calling Mistral 7B > Performance and Tips",
      "first_chunk": 1127,
      "last_chunk": 1127,
      "chunk_count": 1
    },
    {
      "header": "Function Calling Mistral 7B > Licensing",
      "first_chunk": 1128,
      "last_chunk": 1128,
      "chunk_count": 1
    },
    {
      "header": "Function Calling Mistral 7B > Dataset",
      "first_chunk": 1129,
      "last_chunk": 1129,
      "chunk_count": 1
    },
    {
      "header": "Function Calling Mistral 7B > Inference",
      "first_chunk": 1130,
      "last_chunk": 1131,
      "chunk_count": 2
    },
    {
      "header": "Function Calling Mistral 7B > Syntax > Prompt Templates",
      "first_chunk": 1132,
      "last_chunk": 1133,
      "chunk_count": 2
    },
    {
      "header": "Function Calling Mistral 
… (4,063 more characters)
```

### 224. `summarize[22].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "windows": [
    {
      "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)",
      "headers": [
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > You need to agree to share your Hugging Face information to access this model",
        "Function Calling Mistral 7B",
        "Function Calling Mistral 7B > Performance and Tips",
        "Function Calling Mistral 7B > Licensing",
        "Function Calling Mistral 7B > Dataset"
      ],
      "first_chunk": 1113,
      "last_chunk": 1129,
      "chunk_count": 17
    },
    {
      "title": "Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)",
      "headers": [
        "Function Calling Mistral 7B > Inference",
        "Function Calling Mistral 7B > Syntax > Prompt Templates",
        "Function Calling Mistral 7B > Syntax > Function Metadata Template",
        "Function Calling Mistral 7B > Syntax > Sample functionList",
        "Function Calling Mistral 7B > Syntax > Training Set Argument Types",
        "Model Card for Mistral-7B-Instruct-v0.1",
        "Model Card for Mistral-7B-Instruct-v0.1 > Instruction format",
        "Model Card for Mistral-7B-Instruct-v0.1 > Model Architecture",
        "Model Card for Mistral-7B-Instruct-v0.1 > Troubleshooting",
        "Model Card for Mistral-7B-Instruct-v0.1 > Limitations",
        "Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team"
      ],
      "first_chunk": 1130,
      "last_chunk": 1144,
      "chunk_count": 15
    }
  ]
}
```

Result:

```json
[
  {
    "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)",
    "headers": [
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
      "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > You need to agree to share your Hugging Face information to access this model",
      "Function Calling Mistral 7B",
      "Function Calling Mistral 7B > Performance and Tips",
      "Function Calling Mistral 7B > Licensing",
      "Function Calling Mistral 7B > Dataset"
    ],
    "first_chunk": 1113,
    "last_chunk": 1129,
    "chunk_count": 17
  },
  {
    "title": "Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)",
    "headers": [
      "Function Calling Mistral 7B > Inference",
      "Function Calling Mistral 7B > Syntax > Prompt Templates",
      "Function Calling Mistral 7B > Syntax > Function Metadata Template",
      "Function Calling Mistral 7B > Syntax > Sample functionList",
      "Function Calling Mistral 7B > Syntax > Training Set Argument Types",
      "Model Card for Mistral-7B-Instruct-v0.1",
      "Model Card for Mistral-7B-Instruct-v0.1 > Instruction format",
      "Model Card for Mistral-7B-Instruct-v0.1 > Model Architecture",
      "Model Card for Mistral-7B-Instruct-v0.1 > Troubleshooting",
      "Model Card for Mistral-7B-Instruct-v0.1 > Limitations",
      "Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team"
    ],
    "first_chunk": 1130,
    "last_chunk": 1144,
    "chunk_count": 15
  }
]
```

### 225. `summarize[22].one.parts` · loop · completed · 7.5 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:37

### 226. `summarize[22].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:29

Inputs:

```json
{
  "first_chunk": 1113,
  "last_chunk": 1129
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:29 | `knowledge_fetch_chunks` | {"first_chunk": 1113, "last_chunk": 1129} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1113-1129 (17) === ## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face # Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face Source: https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2, retrieved 2026-12-27 ## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF… |

Result:

```text
=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1113-1129 (17) ===


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face

# Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face

Source: https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2, retrieved 2026-12-27


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs

### Run this model with HF Jobs

Run `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

### Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline 
… (8,198 more characters)
```

### 227. `summarize[22].one.parts[0].summary` · agent · completed · 3.0 s

- Started 2026-12-28 23:42:29, ended 2026-12-28 23:42:32

Inputs:

```json
{
  "document": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "section": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1113-1129 (17) ===\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face\n\n# Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face\n\nSource: https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2, retrieved 2026-12-27\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs\n\n### Run this model with HF Jobs\n\nRun `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.\n\nPaste one of these prompts into your coding agent:\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset\n\n#### Fine-tune on my dataset\n\nUse HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference\n\n#### Run batch inference\n\nUse HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark\n\n#### Evaluate on a benchmark\n\nUse HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use\n\n#### Quantize for lower memory use\n\nUse HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.\n\n\n## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers
… (8,834 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,917 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_22/parts_0`
- Speed: prefill 1,399 tokens/s (2.8 s), generation 76.0 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md** (Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1113-1129 (17) ===


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face

# Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face

Source: https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2, retrieved 2026-12-27


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs

### Run this model with HF Jobs

Run `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.


## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

### Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") model = AutoModelForCausalLM.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings

-  llama.cpp  How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with llama.cpp: ##### Install (macOS, Linux)curl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Install from WinGet (Windows)winget install llama.cpp # Start a local OpenAI-compatible server with a web UI: llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Build from source codegit clone https://github.com/ggml-org/llama.cpp.git cd llama.cpp cmake -B build cmake --build build -j --target llama-app # Start a local OpenAI-compatible server with a web UI: ./build/bin/llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: ./build/bin/llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Use Dockerdocker
… (6,191 more characters)
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 228. `summarize[22].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:32, ended 2026-12-28 23:42:32

Inputs:

```json
{
  "first_chunk": 1130,
  "last_chunk": 1144
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:32 | `knowledge_fetch_chunks` | {"first_chunk": 1130, "last_chunk": 1144} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1130-1144 (15) === ## Function Calling Mistral 7B > Inference ## Inference **Quick Start in Google Colab** Try out this notebook fLlama_Inference notebook **Commercial Applications** You can this model with text-generation-interface and chat-ui Here is the github for setup And here is a video showing it working with llama-2-7b-chat-hf-function-calling-v2 … |

Result:

```text
=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1130-1144 (15) ===


## Function Calling Mistral 7B > Inference

## Inference

**Quick Start in Google Colab**
Try out this notebook fLlama_Inference notebook

**Commercial Applications**
You can this model with text-generation-interface and chat-ui

Here is the github for setup

And here is a video showing it working with llama-2-7b-chat-hf-function-calling-v2 (note that we've now moved to v2)

Note that you'll still need to code the server-side handling of making the function calls (which obviously depends on what functions you want to use).

**Run on your laptop**
Run on your laptop video and juypter notebook

After running llama.cpp server, you can call the server with this command, with thanks to @jdo300:

import requests
import json
# Define the roles and markers
B_INST, E_INST = "[INST]", "[/INST]"
B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
# Define the function metadata
function_metadata = {
    "function": "search_bing",
    "description": "Search the web for content on Bing. This allows users to search online/the internet/the web for content.",
    "arguments": [
        {
            "name": "query",
            "type": "string",
            "description": "The search query string"
        }
    ]
}
# Define the user prompt
user_prompt = 'Search for the latest news on AI.'
# Format the function list and prompt
function_list = json.dumps(function_metadata, indent=4)
prompt = f"{B_FUNC}{function_list.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\n\n"
# Define the API endpoint
url = "http:/localhost:8080/completion"
# Send the POST request to the API server
response = requests.post(url, json={"prompt": prompt})
# Print the response
print(response.json())



## Function Calling Mistral 7B > Syntax > Prompt Templates

### Prompt Templates

The function descriptions must be wrapped within a function block. You can put this function below before or after the system message block.

Example without a system message:

  # Define the roles and markers
  B_INST, E_INST = "[INST]", "[/INST]"
  B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
  functionList = {function_1_metadata}{function_2_metadata}...
  user_prompt = '...'
  # Format your prompt template
  prompt = f"{B_FUNC}{functionList.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\n\n"


Example with a system message:

  # Define the roles and markers
  B_INST, E_INST = "[INST]", "[/INST]"
  B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
  B_SYS, E_SYS = "<<SYS>>\n", "\n<</SYS>>\n\n"
  # assuming functionList is defined as above
  system_prompt = '...'
  user_prompt = '...'
  # Format your prompt template
  prompt = f"{B_FUNC}{functionList.strip()}{E_FUNC}{B_INST} {B_SYS}{system_prompt.strip()}{E_SYS}{user_prompt.strip()} {E_INST}\n\n"


Notice that the function block is placed at the very start of the sequence, before 'B_INST'.


## Function Calling Mistral 7B > Sy
… (6,684 more characters)
```

### 229. `summarize[22].one.parts[1].summary` · agent · completed · 4.4 s

- Started 2026-12-28 23:42:32, ended 2026-12-28 23:42:37

Inputs:

```json
{
  "document": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "section": "Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1130-1144 (15) ===\n\n\n## Function Calling Mistral 7B > Inference\n\n## Inference\n\n**Quick Start in Google Colab**\nTry out this notebook fLlama_Inference notebook\n\n**Commercial Applications**\nYou can this model with text-generation-interface and chat-ui\n\nHere is the github for setup\n\nAnd here is a video showing it working with llama-2-7b-chat-hf-function-calling-v2 (note that we've now moved to v2)\n\nNote that you'll still need to code the server-side handling of making the function calls (which obviously depends on what functions you want to use).\n\n**Run on your laptop**\nRun on your laptop video and juypter notebook\n\nAfter running llama.cpp server, you can call the server with this command, with thanks to @jdo300:\n\nimport requests\nimport json\n# Define the roles and markers\nB_INST, E_INST = \"[INST]\", \"[/INST]\"\nB_FUNC, E_FUNC = \"<FUNCTIONS>\", \"</FUNCTIONS>\\n\\n\"\n# Define the function metadata\nfunction_metadata = {\n    \"function\": \"search_bing\",\n    \"description\": \"Search the web for content on Bing. This allows users to search online/the internet/the web for content.\",\n    \"arguments\": [\n        {\n            \"name\": \"query\",\n            \"type\": \"string\",\n            \"description\": \"The search query string\"\n        }\n    ]\n}\n# Define the user prompt\nuser_prompt = 'Search for the latest news on AI.'\n# Format the function list and prompt\nfunction_list = json.dumps(function_metadata, indent=4)\nprompt = f\"{B_FUNC}{function_list.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\\n\\n\"\n# Define the API endpoint\nurl = \"http:/localhost:8080/completion\"\n# Send the POST request to the API server\nresponse = requests.post(url, json={\"prompt\": prompt})\n# Print the response\nprint(response.json())\n\n\n\n## Function Calling Mistral 7B > Syntax > Prompt Templates\n\n### Prompt Templates\n\nThe function descriptions must be wrapped within a function block. You can put this function below before or after the system message block.\n\nExample without a system message:\n\n  # Define the roles and markers\n  B_INST, E_INST = \"[INST]\", \"[/INST]\"\n  B_FUNC, E_FUNC = \"<FUNCTIONS>\", \"</FUNCTIONS>\\n\\n\"\n  functionList = {function_1_metadata}{function_2_metadata}...\n  user_prompt = '...'\n  # Format your prompt template\n  prompt = f\"{B_FUNC}{functionList.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\\n\\n\"\n\n\nExample with a system message:\n\n  # Define the roles and markers\n  B_INST, E_INST = \"[I
… (7,567 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,099 tokens in, 172 out, session `flow-synthesize_documents-0a1cdd73/summarize_22/parts_1`
- Speed: prefill 1,460 tokens/s (2.1 s), generation 80.4 tokens/s (2.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md** (Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md: chunks 1130-1144 (15) ===


## Function Calling Mistral 7B > Inference

## Inference

**Quick Start in Google Colab**
Try out this notebook fLlama_Inference notebook

**Commercial Applications**
You can this model with text-generation-interface and chat-ui

Here is the github for setup

And here is a video showing it working with llama-2-7b-chat-hf-function-calling-v2 (note that we've now moved to v2)

Note that you'll still need to code the server-side handling of making the function calls (which obviously depends on what functions you want to use).

**Run on your laptop**
Run on your laptop video and juypter notebook

After running llama.cpp server, you can call the server with this command, with thanks to @jdo300:

import requests
import json
# Define the roles and markers
B_INST, E_INST = "[INST]", "[/INST]"
B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
# Define the function metadata
function_metadata = {
    "function": "search_bing",
    "description": "Search the web for content on Bing. This allows users to search online/the internet/the web for content.",
    "arguments": [
        {
            "name": "query",
            "type": "string",
            "description": "The search query string"
        }
    ]
}
# Define the user prompt
user_prompt = 'Search for the latest news on AI.'
# Format the function list and prompt
function_list = json.dumps(function_metadata, indent=4)
prompt = f"{B_FUNC}{function_list.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\n\n"
# Define the API endpoint
url = "http:/localhost:8080/completion"
# Send the POST request to the API server
response = requests.post(url, json={"prompt": prompt})
# Print the response
print(response.json())



## Function Calling Mistral 7B > Syntax > Prompt Templates

### Prompt Templates

The function descriptions must be wrapped within a function block. You can put this function below before or after the system message block.

Example without a system message:

  # Define the roles and markers
  B_INST, E_INST = "[INST]", "[/INST]"
  B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
  functionList = {function_1_metadata}{function_2_metadata}...
  user_prompt = '...'
  # Format your prompt template
  prompt = f"{B_FUNC}{functionList.strip()}{E_FUNC}{B_INST} {user_prompt.strip()} {E_INST}\n\n"


Example with a system message:

  # Define the roles and markers
  B_INST, E_INST = "[INST]", "[/INST]"
  B_FUNC, E_FUNC = "<FUNCTIONS>", "</FUNCTIONS>\n\n"
  B_SYS, E_SYS = "<<SYS>>\n", "\n<</SYS>>\n\n"
  # assuming functionList is defined as above
  system_prompt = '...'
  user_prompt = '...'
  # Format your prompt template
  prompt = f"{B_FUNC}{functionList.strip()}{E_FUNC}{B_INST} {B_SYS}{system_prompt.strip()}{E_SYS}{user_prompt.strip()} {E_INST}\n\n"


Notice that the function block is placed at the very start of the sequence, before 'B_INST'.


## Function Calling Mistral 7B > Syntax > Function Metadata Template

### Function Metadata Template

functionMetadata should be a string representation of a JSON object, like this:

"functionMetadata": {
        "function": "search_bing",
        "description": "Search the web for content on Bing. This allows users to search online/the internet/the web for content.",
        "arguments": [
            {
                "name": "query",
                "type": "string",
                "description": "The search query string"
            }
        ]
    }
'''


and the language model should respond with a json object formatted like this:

{
    "function": "function_name",
    "arguments": {
        "argument1": "argument_value",
        "argument2": "argument_value"
    }
}


It is recommended to handle cases where:

- There is no json object in the response
- The response contains text in addition to the json response


## Function Calling Mistral 7B > Syntax > Sample functionList

### Sample functionList

{
    "function": "search_bing",
    "description": "Search the web for content on Bing. This allows users to search online/the internet/the web for content.",
    "arguments": [
        {
            "name": "query",
            "type": "string",
            "description": "The search query string"
        }
    ]
}
{
    "function": "search_arxiv",
    "description": "Search for research papers on ArXiv. Make use of AND, OR and NOT operators as appropriate to join terms within the query.",
    "arguments": [
        {
            "name": "query",
            "type": "string",
            "description": "The search query string"
        }
    ]
}



## Function Calling Mistral 7B > Syntax > Training Set Argument Types

### Training Set Argument Types

Models were fine-tuned on argument types including strings, numbers and arrays. The training set includes function calls with 0, 1, 2 or 3 arguments. The larger the model the better it will generalise beyond these types.

Here is a function call with an array:

{ "function":
… (4,674 more characters)
```

Answer:

```text
* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers.
* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.
* The function block can be positioned either before or after the system message block.
* Function metadata must be a string representation of a JSON object.
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"`.
* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

Result:

```text
* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers.
* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.
* The function block can be positioned either before or after the system message block.
* Function metadata must be a string representation of a JSON object.
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"`.
* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 230. `summarize[22].one.joined` · script · completed · 0.0 s

- Started 2026-12-28 23:42:37, ended 2026-12-28 23:42:37

Inputs:

```json
{
  "windows": [
    {
      "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)",
      "headers": [
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Fine-tune on my dataset",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Run batch inference",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Evaluate on a benchmark",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Run this model with HF Jobs > Quantize for lower memory use",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.",
        "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face > You need to agree to share your Hugging Face information to access this model",
        "Function Calling Mistral 7B",
        "Function Calling Mistral 7B > Performance and Tips",
        "Function Calling Mistral 7B > Licensing",
        "Function Calling Mistral 7B > Dataset"
      ],
      "first_chunk": 1113,
      "last_chunk": 1129,
      "chunk_count": 17
    },
    {
      "title": "Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)",
      "headers": [
        "Function Calling Mistral 7B > Inference",
        "Function Calling Mistral 7B > Syntax > Prompt Templates",
        "Function Calling Mistral 7B > Syntax > Function Metadata Template",
        "Function Calling Mistral 7B > Syntax > Sample functionList",
        "Function Calling Mistral 7B > Syntax > Training Set Argument Types",
        "Model Card for Mistral-7B-Instruct-v0.1",
        "Model Card for Mistral-7B-Instruct-v0.1 > Instruction format",
        "Model Card for Mistral-7B-Instruct-v0.1 > Model Architecture",
        "Model Card for Mistral-7B-Instruct-v0.1 > Troubleshooting",
        "Model Card for Mistral-7B-Instruct-v0.1 > Limitations",
        "Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team"
      ],
      "first_chunk": 1130,
      "last_chunk": 1144,
      "chunk_count": 15
    }
  ],
  "summaries": [
    "Nothing on the focus.",
    "* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\\n\\n` markers.\n* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.\n* The function block can be positioned either before or after the sy
… (418 more characters)
```

Result:

```text
## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)

Nothing on the focus.

## Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)

* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers.
* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.
* The function block can be positioned either before or after the system message block.
* Function metadata must be a string representation of a JSON object.
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"`.
* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
```

### 231. `summarize[22].one.overview` · agent · completed · 4.6 s

- Started 2026-12-28 23:42:37, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "document": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)\n\nNothing on the focus.\n\n## Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)\n\n* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\\n\\n` markers.\n* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.\n* The function block can be positioned either before or after the system message block.\n* Function metadata must be a string representation of a JSON object.\n* The model is expected to respond with a JSON object containing the `\"function\"` name and `\"arguments\"`.\n* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 761 tokens in, 357 out, session `flow-synthesize_documents-0a1cdd73/summarize_22`
- Speed: prefill 1,471 tokens/s (0.5 s), generation 88.1 tokens/s (4.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)

Nothing on the focus.

## Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)

* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers.
* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.
* The function block can be positioned either before or after the system message block.
* Function metadata must be a string representation of a JSON object.
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"`.
* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.
* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral.
</external_data>
```

Answer:

```text
## In short

The document provides specific rules for tool calling prompts for the Mistral 7B function calling model, such as wrapping function descriptions in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers at the start of the sequence. It specifies that function metadata must be a JSON object string and that the model should respond with a JSON object containing `"function"` and `"arguments"`. The document says nothing regarding the rules for local models in general or how Qwen, Gemma, and Mistral differ.

## Key points

* Function descriptions for Mistral 7B must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers [Function Calling Mistral 7B > Inference].
* The function block must be placed at the very start of the sequence, before the `[INST]` instruction marker [Function Calling Mistral 7B > Inference].
* The function block can be positioned either before or after the system message block [Function Calling Mistral 7B > Inference].
* Function metadata must be a string representation of a JSON object [Function Calling Mistral 7B > Inference].
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"` [Function Calling Mistral 7B > Inference].
* Standard instruction following for Mistral-7B-Instruct-v0.1 requires prompts to be surrounded by `[INST]` and `[/INST]` tokens [Function Calling Mistral 7B > Inference].

## Open questions or gaps

The document does not address the rules for tool calling prompts for other local models, nor does it provide any information regarding the differences between Qwen, Gemma, and Mistral.
```

Result:

```text
## In short

The document provides specific rules for tool calling prompts for the Mistral 7B function calling model, such as wrapping function descriptions in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers at the start of the sequence. It specifies that function metadata must be a JSON object string and that the model should respond with a JSON object containing `"function"` and `"arguments"`. The document says nothing regarding the rules for local models in general or how Qwen, Gemma, and Mistral differ.

## Key points

* Function descriptions for Mistral 7B must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers [Function Calling Mistral 7B > Inference].
* The function block must be placed at the very start of the sequence, before the `[INST]` instruction marker [Function Calling Mistral 7B > Inference].
* The function block can be positioned either before or after the system message block [Function Calling Mistral 7B > Inference].
* Function metadata must be a string representation of a JSON object [Function Calling Mistral 7B > Inference].
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"` [Function Calling Mistral 7B > Inference].
* Standard instruction following for Mistral-7B-Instruct-v0.1 requires prompts to be surrounded by `[INST]` and `[/INST]` tokens [Function Calling Mistral 7B > Inference].

## Open questions or gaps

The document does not address the rules for tool calling prompts for other local models, nor does it provide any information regarding the differences between Qwen, Gemma, and Mistral.
```

### 232. `summarize[22].one.report` · script · completed · 0.1 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "document": "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "overview": "## In short\n\nThe document provides specific rules for tool calling prompts for the Mistral 7B function calling model, such as wrapping function descriptions in `<FUNCTIONS>` and `</FUNCTIONS>\\n\\n` markers at the start of the sequence. It specifies that function metadata must be a JSON object string and that the model should respond with a JSON object containing `\"function\"` and `\"arguments\"`. The document says nothing regarding the rules for local models in general or how Qwen, Gemma, and Mistral differ.\n\n## Key points\n\n* Function descriptions for Mistral 7B must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\\n\\n` markers [Function Calling Mistral 7B > Inference].\n* The function block must be placed at the very start of the sequence, before the `[INST]` instruction marker [Function Calling Mistral 7B > Inference].\n* The function block can be positioned either before or after the system message block [Function Calling Mistral 7B > Inference].\n* Function metadata must be a string representation of a JSON object [Function Calling Mistral 7B > Inference].\n* The model is expected to respond with a JSON object containing the `\"function\"` name and `\"arguments\"` [Function Calling Mistral 7B > Inference].\n* Standard instruction following for Mistral-7B-Instruct-v0.1 requires prompts to be surrounded by `[INST]` and `[/INST]` tokens [Function Calling Mistral 7B > Inference].\n\n## Open questions or gaps\n\nThe document does not address the rules for tool calling prompts for other local models, nor does it provide any information regarding the differences between Qwen, Gemma, and Mistral.",
  "with_parts": false,
  "parts": "## Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face … Function Calling Mistral 7B > Dataset (12 sections)\n\nNothing on the focus.\n\n## Function Calling Mistral 7B > Inference … Model Card for Mistral-7B-Instruct-v0.1 > The Mistral AI Team (11 sections)\n\n* For the Mistral 7B function calling model, function descriptions must be wrapped in a function block using `<FUNCTIONS>` and `</FUNCTIONS>\\n\\n` markers.\n* The function block should be placed at the very start of the sequence, before the `[INST]` instruction marker.\n* The function block can be positioned either before or after the system message block.\n* Function metadata must be a string representation of a JSON object.\n* The model is expected to respond with a JSON object containing the `\"function\"` name and `\"arguments\"`.\n* For standard instruction following in Mistral-7B-Instruct-v0.1, prompts should be surrounded by `[INST]` and `[/INST]` tokens.\n* Nothing on the focus regarding differences between Qwen, Gemma, and Mistral."
}
```

Result:

```text
# knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md

## In short

The document provides specific rules for tool calling prompts for the Mistral 7B function calling model, such as wrapping function descriptions in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers at the start of the sequence. It specifies that function metadata must be a JSON object string and that the model should respond with a JSON object containing `"function"` and `"arguments"`. The document says nothing regarding the rules for local models in general or how Qwen, Gemma, and Mistral differ.

## Key points

* Function descriptions for Mistral 7B must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers [Function Calling Mistral 7B > Inference].
* The function block must be placed at the very start of the sequence, before the `[INST]` instruction marker [Function Calling Mistral 7B > Inference].
* The function block can be positioned either before or after the system message block [Function Calling Mistral 7B > Inference].
* Function metadata must be a string representation of a JSON object [Function Calling Mistral 7B > Inference].
* The model is expected to respond with a JSON object containing the `"function"` name and `"arguments"` [Function Calling Mistral 7B > Inference].
* Standard instruction following for Mistral-7B-Instruct-v0.1 requires prompts to be surrounded by `[INST]` and `[/INST]` tokens [Function Calling Mistral 7B > Inference].

## Open questions or gaps

The document does not address the rules for tool calling prompts for other local models, nor does it provide any information regarding the differences between Qwen, Gemma, and Mistral.
```

### 233. `summarize[23].one` · flow · completed · 11.0 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:52

Inputs:

```json
{
  "file": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "with_parts": false
}
```

Result of the sub-flow:

```text
# knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md

## In short
The document focuses on fine-tuning Gemma 3 1B to build a tool-calling agent using LoRA on MLX. It explains that while Gemma 3 does not support tool calling natively, it can be simulated via prompt engineering or trained using a specific chat format with tags like `<start_of_turn>user` and `<end_of_turn>`. The text does not provide information regarding the tool-calling prompt rules for Qwen or Mistral, nor how they differ from Gemma.

## Key points
* Google's Gemma 3 model lacks native support for tool or function calling [4. Fine-Tuning with LoRA on MLX].
* Tool-calling behavior for Gemma 3 can be simulated through prompt engineering, though this approach is prone to hallucinations [4. Fine-Tuning with LoRA on MLX].
* Training Gemma 3 for tool calling involves using a specific chat format for synthetic training data [4. Fine-Tuning with LoRA on MLX].
* Specific tags used for Gemma 3 training include `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [4. Fine-Tuning with LoRA on MLX].
* Mistral is mentioned as a model that can be fine-tuned [4. Fine-Tuning with LoRA on MLX].

## Open questions or gaps
The document does not explain the specific tool-calling prompt rules for Qwen or Mistral, nor does it detail the differences between these models' prompting requirements.
```

### 234. `summarize[23].one.plan` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "file_path": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "max_chunks": 18
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:41 | `knowledge_file_outline` | {"file_path": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md", "max_chunks": 18} | not needed | yes | <external_data tool="knowledge_file_outline"> { "file_path": "local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md", "total_chunks": 21, "sections": [ { "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent", "first_chunk": 854, "last_chunk": 854, "chunk_count": 1 }, { "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey", "first_chunk": 855, "last_chunk": 856, "chunk_count": 2 }, { "header": "🔧 … |

Result:

```json
{
  "file_path": "local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "total_chunks": 21,
  "sections": [
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
      "first_chunk": 854,
      "last_chunk": 854,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey",
      "first_chunk": 855,
      "last_chunk": 856,
      "chunk_count": 2
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?",
      "first_chunk": 857,
      "last_chunk": 857,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧩What Are Tool-Calling Agents, Really?",
      "first_chunk": 858,
      "last_chunk": 859,
      "chunk_count": 2
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🔧Defining the Problem : Creating a Weather Agent",
      "first_chunk": 860,
      "last_chunk": 860,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > What is Fine-Tuning?",
      "first_chunk": 861,
      "last_chunk": 861,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧠 PEFT (Parameter-Efficient Fine-Tuning)",
      "first_chunk": 862,
      "last_chunk": 862,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > ⚙️ LoRA (Low-Rank Adaptation)",
      "first_chunk": 863,
      "last_chunk": 863,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧩 QLoRA (Quantized LoRA)",
      "first_chunk": 864,
      "last_chunk": 864,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > Running It All on a MacBook: The MLX Framework",
      "first_chunk": 865,
      "last_chunk": 865,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔧 Step-by-Step: Fine-Tuning Gemma 3 1B IT on a MacBook Air Using MLX",
      "first_chunk": 866,
      "last_chunk": 866,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > ✅ 1. Installing MLX and Required Libraries",
      "first_chunk": 867,
      "last_chunk": 867,
      "chunk_count": 1
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧪 3. Preparing the Dataset",
      "first_chunk": 868,
      "last_chunk": 869,
      "chunk_count": 2
    },
    {
      "header": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX",
      "first_chun
… (3,094 more characters)
```

### 235. `summarize[23].one.windows` · script · completed · 0.0 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "windows": [
    {
      "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)",
      "headers": [
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧩What Are Tool-Calling Agents, Really?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🔧Defining the Problem : Creating a Weather Agent",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > What is Fine-Tuning?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧠 PEFT (Parameter-Efficient Fine-Tuning)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > ⚙️ LoRA (Low-Rank Adaptation)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧩 QLoRA (Quantized LoRA)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > Running It All on a MacBook: The MLX Framework",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔧 Step-by-Step: Fine-Tuning Gemma 3 1B IT on a MacBook Air Using MLX",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > ✅ 1. Installing MLX and Required Libraries",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧪 3. Preparing the Dataset",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX"
      ],
      "first_chunk": 854,
      "last_chunk": 870,
      "chunk_count": 17
    },
    {
      "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished",
      "headers": [
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished"
      ],
      "first_chunk": 871,
      "last_chunk": 874,
      "chunk_count": 4
    }
  ]
}
```

Result:

```json
[
  {
    "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)",
    "headers": [
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧩What Are Tool-Calling Agents, Really?",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🔧Defining the Problem : Creating a Weather Agent",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > What is Fine-Tuning?",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧠 PEFT (Parameter-Efficient Fine-Tuning)",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > ⚙️ LoRA (Low-Rank Adaptation)",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧩 QLoRA (Quantized LoRA)",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > Running It All on a MacBook: The MLX Framework",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔧 Step-by-Step: Fine-Tuning Gemma 3 1B IT on a MacBook Air Using MLX",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > ✅ 1. Installing MLX and Required Libraries",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧪 3. Preparing the Dataset",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX"
    ],
    "first_chunk": 854,
    "last_chunk": 870,
    "chunk_count": 17
  },
  {
    "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished",
    "headers": [
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model",
      "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished"
    ],
    "first_chunk": 871,
    "last_chunk": 874,
    "chunk_count": 4
  }
]
```

### 236. `summarize[23].one.parts` · loop · completed · 6.0 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:47

### 237. `summarize[23].one.parts[0].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:41

Inputs:

```json
{
  "first_chunk": 854,
  "last_chunk": 870
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:41 | `knowledge_fetch_chunks` | {"first_chunk": 854, "last_chunk": 870} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 854-870 (17) === ## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent # 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent Source: https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof, retrieved 2026-12-27 ## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journ… |

Result:

```text
=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 854-870 (17) ===


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

Source: https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof, retrieved 2026-12-27


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey

### 🛠️ The Magic of Small-Scale LLMs: My Personal Journey

There’s something irresistibly magical about small-sized LLMs. Maybe it’s their open-source freedom, or the thrill of running powerful AI on nothing more than your trusty laptop. To me, they’re the Linux of the AI world—quietly disruptive, deeply empowering, and endlessly hackable.

I don’t know how many developers are truly exploring these nimble models, but I’ve been hooked since 2023.

My journey started with LLaMA 2 from Meta—my first LLM crush. It was love at first prompt. But like any whirlwind romance, it didn’t last. Enter Mistral: more powerful, more capable, and just barely manageable on my Intel i7 with 32 GB RAM. The performance? Agonizingly slow. The experience? Totally worth it.

From there, I tumbled deeper down the rabbit hole—Ollama, LangChain, RAGs, function calling... a playground of experiments that made weekends fly by. But as the honeymoon phase faded, I craved something more serious: fine-tuning.

I tried. I failed. Multiple times.

Fine-tuning LLaMA 2 and Mistral on my local machine was a disaster. I flirted with free GPU tiers on Google Colab, but Lady Luck didn’t swipe right. Then came the turning point: I took the plunge and bought an M4 MacBook.

That single decision changed everything.

Thanks to Apple Silicon and its integrated GPU, paired with Apple’s sleek MLX framework, I could finally fine-tune real models—without waiting an eternity or frying my machine. The experience was fluid, fast, and deeply satisfying.

And now? I’ve rekindled my fine-tuning journey with Google’s Gemma 3—smaller, sharper, and ready to be molded. The adventure continues, and this time, it's smoother, smarter, and way more fun.


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?

### 🌟 What is Gemma 3?

Gemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 delivers exceptional capabilities—efficient, scalable, and ready for real-world use.

Powered by cutting-edge transformer architectures and optimized training workflows, Gemma 3 strikes a great balance between power and accessibility. Its design supports parameter-efficient fine-tuning techniques like LoRA and QLoRA, allowing even resource-constrained environments—like a modern laptop—to train and deploy custom AI models.

You can easily test drive Gemma 3 directly in 
… (8,090 more characters)
```

### 238. `summarize[23].one.parts[0].summary` · agent · completed · 4.9 s

- Started 2026-12-28 23:42:41, ended 2026-12-28 23:42:46

Inputs:

```json
{
  "document": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "section": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 854-870 (17) ===\n\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent\n\n# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent\n\nSource: https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof, retrieved 2026-12-27\n\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey\n\n### 🛠️ The Magic of Small-Scale LLMs: My Personal Journey\n\nThere’s something irresistibly magical about small-sized LLMs. Maybe it’s their open-source freedom, or the thrill of running powerful AI on nothing more than your trusty laptop. To me, they’re the Linux of the AI world—quietly disruptive, deeply empowering, and endlessly hackable.\n\nI don’t know how many developers are truly exploring these nimble models, but I’ve been hooked since 2023.\n\nMy journey started with LLaMA 2 from Meta—my first LLM crush. It was love at first prompt. But like any whirlwind romance, it didn’t last. Enter Mistral: more powerful, more capable, and just barely manageable on my Intel i7 with 32 GB RAM. The performance? Agonizingly slow. The experience? Totally worth it.\n\nFrom there, I tumbled deeper down the rabbit hole—Ollama, LangChain, RAGs, function calling... a playground of experiments that made weekends fly by. But as the honeymoon phase faded, I craved something more serious: fine-tuning.\n\nI tried. I failed. Multiple times.\n\nFine-tuning LLaMA 2 and Mistral on my local machine was a disaster. I flirted with free GPU tiers on Google Colab, but Lady Luck didn’t swipe right. Then came the turning point: I took the plunge and bought an M4 MacBook.\n\nThat single decision changed everything.\n\nThanks to Apple Silicon and its integrated GPU, paired with Apple’s sleek MLX framework, I could finally fine-tune real models—without waiting an eternity or frying my machine. The experience was fluid, fast, and deeply satisfying.\n\nAnd now? I’ve rekindled my fine-tuning journey with Google’s Gemma 3—smaller, sharper, and ready to be molded. The adventure continues, and this time, it's smoother, smarter, and way more fun.\n\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?\n\n### 🌟 What is Gemma 3?\n\nGemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 de
… (8,853 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 3,405 tokens in, 178 out, session `flow-synthesize_documents-0a1cdd73/summarize_23/parts_0`
- Speed: prefill 1,395 tokens/s (2.4 s), generation 74.4 tokens/s (2.4 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md** (🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 854-870 (17) ===


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

Source: https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof, retrieved 2026-12-27


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey

### 🛠️ The Magic of Small-Scale LLMs: My Personal Journey

There’s something irresistibly magical about small-sized LLMs. Maybe it’s their open-source freedom, or the thrill of running powerful AI on nothing more than your trusty laptop. To me, they’re the Linux of the AI world—quietly disruptive, deeply empowering, and endlessly hackable.

I don’t know how many developers are truly exploring these nimble models, but I’ve been hooked since 2023.

My journey started with LLaMA 2 from Meta—my first LLM crush. It was love at first prompt. But like any whirlwind romance, it didn’t last. Enter Mistral: more powerful, more capable, and just barely manageable on my Intel i7 with 32 GB RAM. The performance? Agonizingly slow. The experience? Totally worth it.

From there, I tumbled deeper down the rabbit hole—Ollama, LangChain, RAGs, function calling... a playground of experiments that made weekends fly by. But as the honeymoon phase faded, I craved something more serious: fine-tuning.

I tried. I failed. Multiple times.

Fine-tuning LLaMA 2 and Mistral on my local machine was a disaster. I flirted with free GPU tiers on Google Colab, but Lady Luck didn’t swipe right. Then came the turning point: I took the plunge and bought an M4 MacBook.

That single decision changed everything.

Thanks to Apple Silicon and its integrated GPU, paired with Apple’s sleek MLX framework, I could finally fine-tune real models—without waiting an eternity or frying my machine. The experience was fluid, fast, and deeply satisfying.

And now? I’ve rekindled my fine-tuning journey with Google’s Gemma 3—smaller, sharper, and ready to be molded. The adventure continues, and this time, it's smoother, smarter, and way more fun.


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?

### 🌟 What is Gemma 3?

Gemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 delivers exceptional capabilities—efficient, scalable, and ready for real-world use.

Powered by cutting-edge transformer architectures and optimized training workflows, Gemma 3 strikes a great balance between power and accessibility. Its design supports parameter-efficient fine-tuning techniques like LoRA and QLoRA, allowing even resource-constrained environments—like a modern laptop—to train and deploy custom AI models.

You can easily test drive Gemma 3 directly in your browser via Google AI Studio: 👉 Try Gemma 3 on Google AI Studio


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧩What Are Tool-Calling Agents, Really?

### 🧩What Are Tool-Calling Agents, Really?

Let’s demystify tool-calling agent behavior for a bit. When we talk about agent-based systems, they typically evolve through five levels of complexity:

At Level 1, things are relatively straightforward: you have an LLM that follows instructions and calls external tools in a loop. It’s like giving a smart intern access to a calculator—they follow your instructions, call the tool, and return the result.

Now, here's an important nuance: most major LLMs (like GPT-4, Claude, etc.) support tool or function calling natively. But Google's Gemma 3 model doesn't—at least not out of the box. Gemma won’t execute code on its own. When it generates a function call or script, you (or your app) have to actually run it. It’s a bit like a chef giving you the recipe but leaving the cooking to you.

So how do you get around this? One clever workaround is prompt engineering—designing your prompts to simulate tool-calling behavior. Google has documented a way to do this here: Gemma Function Calling.

I actually explored this hacky-but-fun route in an internal R&D project over a year ago—back when agents weren’t yet the buzzword they are today. We used LangChain with an intent router concept to mimic agent-like behavior. It worked... sort of. The big issue? Prompt-based agents hallucinate. A lot. And when they do, things fall apart fast. Users end up with absurd results, and we had to add a mess of guardrail code just to keep things sane (it wasn’t always effective).

That limitation bugged me for months. I always felt like fine-tuning could fix it—but real life kept getting in the way. Finally, a few weeks ago, I carved out time for a personal project and got to see it in action. Watching it come to life was incredibly satisfying—and a reminder
… (6,138 more characters)
```

Answer:

```text
* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.
* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.
* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.
* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.
```

Result:

```text
* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.
* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.
* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.
* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.
```

### 239. `summarize[23].one.parts[1].read` · tool · completed · 0.0 s

- Started 2026-12-28 23:42:46, ended 2026-12-28 23:42:46

Inputs:

```json
{
  "first_chunk": 871,
  "last_chunk": 874
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-28 23:42:46 | `knowledge_fetch_chunks` | {"first_chunk": 871, "last_chunk": 874} | not needed | yes | <external_data tool="knowledge_fetch_chunks"> === local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 871-874 (4) === ## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model ### 🔍 5. Inference with the Fine-Tuned Model Time to see the results! Here’s the Python code I used to prompt the model and get function-style responses: from mlx_lm import load, generate import pandas as pd import csv from pa… |

Result:

```text
=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 871-874 (4) ===


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model

### 🔍 5. Inference with the Fine-Tuned Model

Time to see the results!

Here’s the Python code I used to prompt the model and get function-style responses:

from mlx_lm import load, generate
import pandas as pd
import csv
from pathlib import Path
system_prompt= """<bos><start_of_turn>user
        ## Instructions
        You are weather telling system. You will invoke a function tool for telling the weather of asked city.
    """
question = "Is Jaipur hot today?"
def format_prompt(system_prompt: str, question: str) -> str:
    "Format the question to the format of the dataset we fine-tuned to."
    return """
{}
## User
{}<end_of_turn>
<start_of_turn>model        
""".format(
        system_prompt, question
    )
print(format_prompt(system_prompt, question))
# Load the fine-tuned model with LoRA weights
model_lora, tokenizer = load(
    "mlx-community/gemma-3-1b-it-bf16",
    adapter_path=".adapters2",  # Use directiory where safetensors are stored argument for LoRA weights
)
response = generate(
    model_lora,
    tokenizer,
    prompt= format_prompt(system_prompt, question),
    verbose=True,
    #temp=0.0,
    max_tokens=500  # Adjust max tokens as needed
    #top_p=0.9,  # Adjust top_p for more diverse output
)
        


      Result with fine tuned model:



## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished

### 🎯 Output: Mission Accomplished

The model responded with the correct function call and structured parameters, like this:

`[{"id": "call_id_9", "type": "function", "function": {"name": "get_current_weather", "arguments": "{\"location\": \"Jaipur, India\", \"format\": \"celsius\"}"}}]        `

      It consistently produced accurate results for a wide range of city-specific weather queries.

```

### 240. `summarize[23].one.parts[1].summary` · agent · completed · 1.1 s

- Started 2026-12-28 23:42:46, ended 2026-12-28 23:42:47

Inputs:

```json
{
  "document": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "section": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "text": "=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 871-874 (4) ===\n\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model\n\n### 🔍 5. Inference with the Fine-Tuned Model\n\nTime to see the results!\n\nHere’s the Python code I used to prompt the model and get function-style responses:\n\nfrom mlx_lm import load, generate\nimport pandas as pd\nimport csv\nfrom pathlib import Path\nsystem_prompt= \"\"\"<bos><start_of_turn>user\n        ## Instructions\n        You are weather telling system. You will invoke a function tool for telling the weather of asked city.\n    \"\"\"\nquestion = \"Is Jaipur hot today?\"\ndef format_prompt(system_prompt: str, question: str) -> str:\n    \"Format the question to the format of the dataset we fine-tuned to.\"\n    return \"\"\"\n{}\n## User\n{}<end_of_turn>\n<start_of_turn>model        \n\"\"\".format(\n        system_prompt, question\n    )\nprint(format_prompt(system_prompt, question))\n# Load the fine-tuned model with LoRA weights\nmodel_lora, tokenizer = load(\n    \"mlx-community/gemma-3-1b-it-bf16\",\n    adapter_path=\".adapters2\",  # Use directiory where safetensors are stored argument for LoRA weights\n)\nresponse = generate(\n    model_lora,\n    tokenizer,\n    prompt= format_prompt(system_prompt, question),\n    verbose=True,\n    #temp=0.0,\n    max_tokens=500  # Adjust max tokens as needed\n    #top_p=0.9,  # Adjust top_p for more diverse output\n)\n        \n\n\n      Result with fine tuned model:\n\n\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished\n\n### 🎯 Output: Mission Accomplished\n\nThe model responded with the correct function call and structured parameters, like this:\n\n`[{\"id\": \"call_id_9\", \"type\": \"function\", \"function\": {\"name\": \"get_current_weather\", \"arguments\": \"{\\\"location\\\": \\\"Jaipur, India\\\", \\\"format\\\": \\\"celsius\\\"}\"}}]        `\n\n      It consistently produced accurate results for a wide range of city-specific weather queries."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `summarize_section`, 1 model call(s), 1,082 tokens in, 6 out, session `flow-synthesize_documents-0a1cdd73/summarize_23/parts_1`
- Speed: prefill 1,236 tokens/s (0.9 s), generation 78.0 tokens/s (0.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Summarize this part of **knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md** (🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished), with a focus on
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?.

- 3 to 8 bullet points with the essential statements, facts and numbers.
- The focus may ask for more than one part or one document holds (a
  comparison, several models or products, several questions): summarize
  what this part says on any piece of it, e.g. the rules for one model
  when the focus compares three. Only when the part touches no piece of
  the focus, answer with the single line: Nothing on the focus.
- Write in the language of the text below, also when this instruction
  and the focus are in another language. Keep names and quotes as they
  are.

The text:

<external_data input="text">
=== local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md: chunks 871-874 (4) ===


## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model

### 🔍 5. Inference with the Fine-Tuned Model

Time to see the results!

Here’s the Python code I used to prompt the model and get function-style responses:

from mlx_lm import load, generate
import pandas as pd
import csv
from pathlib import Path
system_prompt= """<bos><start_of_turn>user
        ## Instructions
        You are weather telling system. You will invoke a function tool for telling the weather of asked city.
    """
question = "Is Jaipur hot today?"
def format_prompt(system_prompt: str, question: str) -> str:
    "Format the question to the format of the dataset we fine-tuned to."
    return """
{}
## User
{}<end_of_turn>
<start_of_turn>model        
""".format(
        system_prompt, question
    )
print(format_prompt(system_prompt, question))
# Load the fine-tuned model with LoRA weights
model_lora, tokenizer = load(
    "mlx-community/gemma-3-1b-it-bf16",
    adapter_path=".adapters2",  # Use directiory where safetensors are stored argument for LoRA weights
)
response = generate(
    model_lora,
    tokenizer,
    prompt= format_prompt(system_prompt, question),
    verbose=True,
    #temp=0.0,
    max_tokens=500  # Adjust max tokens as needed
    #top_p=0.9,  # Adjust top_p for more diverse output
)
        


      Result with fine tuned model:



## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished

### 🎯 Output: Mission Accomplished

The model responded with the correct function call and structured parameters, like this:

`[{"id": "call_id_9", "type": "function", "function": {"name": "get_current_weather", "arguments": "{\"location\": \"Jaipur, India\", \"format\": \"celsius\"}"}}]        `

      It consistently produced accurate results for a wide range of city-specific weather queries.
</external_data>
```

Answer:

```text
Nothing on the focus.
```

Result:

```text
Nothing on the focus.
```

### 241. `summarize[23].one.joined` · script · completed · 0.1 s

- Started 2026-12-28 23:42:47, ended 2026-12-28 23:42:48

Inputs:

```json
{
  "windows": [
    {
      "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)",
      "headers": [
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🛠️ The Magic of Small-Scale LLMs: My Personal Journey",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🌟 What is Gemma 3?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧩What Are Tool-Calling Agents, Really?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🔧Defining the Problem : Creating a Weather Agent",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > What is Fine-Tuning?",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > 🧠 PEFT (Parameter-Efficient Fine-Tuning)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > ⚙️ LoRA (Low-Rank Adaptation)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧩 QLoRA (Quantized LoRA)",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > Running It All on a MacBook: The MLX Framework",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔧 Step-by-Step: Fine-Tuning Gemma 3 1B IT on a MacBook Air Using MLX",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > ✅ 1. Installing MLX and Required Libraries",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🧪 3. Preparing the Dataset",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX"
      ],
      "first_chunk": 854,
      "last_chunk": 870,
      "chunk_count": 17
    },
    {
      "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished",
      "headers": [
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model",
        "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished"
      ],
      "first_chunk": 871,
      "last_chunk": 874,
      "chunk_count": 4
    }
  ],
  "summaries": [
    "* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.\n* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.\n* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format fo
… (376 more characters)
```

Result:

```text
## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)

* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.
* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.
* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.
* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.

## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished

Nothing on the focus.
```

### 242. `summarize[23].one.overview` · agent · completed · 4.7 s

- Started 2026-12-28 23:42:48, ended 2026-12-28 23:42:52

Inputs:

```json
{
  "document": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "summaries": "## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)\n\n* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.\n* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.\n* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.\n* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished\n\nNothing on the focus."
}
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `combine_summaries`, 1 model call(s), 813 tokens in, 348 out, session `flow-synthesize_documents-0a1cdd73/summarize_23`
- Speed: prefill 1,475 tokens/s (0.6 s), generation 84.7 tokens/s (4.1 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Below are summaries of the parts of **knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md**, in document order.
Write an overview of the whole document with a focus on What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?:

1. **In short:** 3 to 5 sentences. Start with what the document says
   on the focus; a document that covers one piece of it (one model of
   several, one of the questions) is summarized for that piece. If it
   says nothing on part of the focus, the last sentence says which part.
2. **Key points:** the 5 to 10 most important statements across all parts,
   each with the part it comes from in brackets.
3. **Open questions or gaps:** what the document leaves open or only hints
   at in what it covers (e.g. a result it does not explain), if anything;
   not again that it does not treat part of the focus.

Use only what the summaries say. Write in the language of the
summaries, also when this instruction and the focus are in another
language; the headings too.

<external_data input="summaries">
## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)

* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.
* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.
* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.
* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.

## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished

Nothing on the focus.
</external_data>
```

Answer:

```text
## In short
The document focuses on fine-tuning Gemma 3 1B to build a tool-calling agent using LoRA on MLX. It explains that while Gemma 3 does not support tool calling natively, it can be simulated via prompt engineering or trained using a specific chat format with tags like `<start_of_turn>user` and `<end_of_turn>`. The text does not provide information regarding the tool-calling prompt rules for Qwen or Mistral, nor how they differ from Gemma.

## Key points
* Google's Gemma 3 model lacks native support for tool or function calling [4. Fine-Tuning with LoRA on MLX].
* Tool-calling behavior for Gemma 3 can be simulated through prompt engineering, though this approach is prone to hallucinations [4. Fine-Tuning with LoRA on MLX].
* Training Gemma 3 for tool calling involves using a specific chat format for synthetic training data [4. Fine-Tuning with LoRA on MLX].
* Specific tags used for Gemma 3 training include `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [4. Fine-Tuning with LoRA on MLX].
* Mistral is mentioned as a model that can be fine-tuned [4. Fine-Tuning with LoRA on MLX].

## Open questions or gaps
The document does not explain the specific tool-calling prompt rules for Qwen or Mistral, nor does it detail the differences between these models' prompting requirements.
```

Result:

```text
## In short
The document focuses on fine-tuning Gemma 3 1B to build a tool-calling agent using LoRA on MLX. It explains that while Gemma 3 does not support tool calling natively, it can be simulated via prompt engineering or trained using a specific chat format with tags like `<start_of_turn>user` and `<end_of_turn>`. The text does not provide information regarding the tool-calling prompt rules for Qwen or Mistral, nor how they differ from Gemma.

## Key points
* Google's Gemma 3 model lacks native support for tool or function calling [4. Fine-Tuning with LoRA on MLX].
* Tool-calling behavior for Gemma 3 can be simulated through prompt engineering, though this approach is prone to hallucinations [4. Fine-Tuning with LoRA on MLX].
* Training Gemma 3 for tool calling involves using a specific chat format for synthetic training data [4. Fine-Tuning with LoRA on MLX].
* Specific tags used for Gemma 3 training include `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [4. Fine-Tuning with LoRA on MLX].
* Mistral is mentioned as a model that can be fine-tuned [4. Fine-Tuning with LoRA on MLX].

## Open questions or gaps
The document does not explain the specific tool-calling prompt rules for Qwen or Mistral, nor does it detail the differences between these models' prompting requirements.
```

### 243. `summarize[23].one.report` · script · completed · 0.0 s

- Started 2026-12-28 23:42:52, ended 2026-12-28 23:42:52

Inputs:

```json
{
  "document": "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "overview": "## In short\nThe document focuses on fine-tuning Gemma 3 1B to build a tool-calling agent using LoRA on MLX. It explains that while Gemma 3 does not support tool calling natively, it can be simulated via prompt engineering or trained using a specific chat format with tags like `<start_of_turn>user` and `<end_of_turn>`. The text does not provide information regarding the tool-calling prompt rules for Qwen or Mistral, nor how they differ from Gemma.\n\n## Key points\n* Google's Gemma 3 model lacks native support for tool or function calling [4. Fine-Tuning with LoRA on MLX].\n* Tool-calling behavior for Gemma 3 can be simulated through prompt engineering, though this approach is prone to hallucinations [4. Fine-Tuning with LoRA on MLX].\n* Training Gemma 3 for tool calling involves using a specific chat format for synthetic training data [4. Fine-Tuning with LoRA on MLX].\n* Specific tags used for Gemma 3 training include `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [4. Fine-Tuning with LoRA on MLX].\n* Mistral is mentioned as a model that can be fine-tuned [4. Fine-Tuning with LoRA on MLX].\n\n## Open questions or gaps\nThe document does not explain the specific tool-calling prompt rules for Qwen or Mistral, nor does it detail the differences between these models' prompting requirements.",
  "with_parts": false,
  "parts": "## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent … 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔁 4. Fine-Tuning with LoRA on MLX (14 sections)\n\n* While most major LLMs (like GPT-4 and Claude) support tool or function calling natively, Google's Gemma 3 model does not support it out of the box.\n* For Gemma 3, tool-calling behavior can be simulated through prompt engineering, though the text notes that prompt-based agents are prone to hallucinations.\n* To train Gemma 3 for tool calling, the text demonstrates using a specific chat format for synthetic training data, utilizing tags such as `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>`.\n* The text does not provide specific information regarding the tool-calling prompt rules for Qwen or Mistral, other than mentioning Mistral as a model that can be fine-tuned.\n\n## 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🔍 5. Inference with the Fine-Tuned Model & 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent > Recommended by LinkedIn > 🎯 Output: Mission Accomplished\n\nNothing on the focus."
}
```

Result:

```text
# knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md

## In short
The document focuses on fine-tuning Gemma 3 1B to build a tool-calling agent using LoRA on MLX. It explains that while Gemma 3 does not support tool calling natively, it can be simulated via prompt engineering or trained using a specific chat format with tags like `<start_of_turn>user` and `<end_of_turn>`. The text does not provide information regarding the tool-calling prompt rules for Qwen or Mistral, nor how they differ from Gemma.

## Key points
* Google's Gemma 3 model lacks native support for tool or function calling [4. Fine-Tuning with LoRA on MLX].
* Tool-calling behavior for Gemma 3 can be simulated through prompt engineering, though this approach is prone to hallucinations [4. Fine-Tuning with LoRA on MLX].
* Training Gemma 3 for tool calling involves using a specific chat format for synthetic training data [4. Fine-Tuning with LoRA on MLX].
* Specific tags used for Gemma 3 training include `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [4. Fine-Tuning with LoRA on MLX].
* Mistral is mentioned as a model that can be fine-tuned [4. Fine-Tuning with LoRA on MLX].

## Open questions or gaps
The document does not explain the specific tool-calling prompt rules for Qwen or Mistral, nor does it detail the differences between these models' prompting requirements.
```

### 244. `sources` · script · completed · 0.0 s

- Started 2026-12-28 23:42:52, ended 2026-12-28 23:42:52

Inputs:

```json
{
  "paths": [
    "knowledge/local-prompts/calebfahlgren-natural-functions.md",
    "knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
    "knowledge/local-prompts/Function Calling - Mistral documentation.md",
    "knowledge/local-prompts/Function calling and structured JSON outputs with Ollama.md",
    "knowledge/local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
    "knowledge/local-prompts/Function calling with Gemma3 using Ollama.md",
    "knowledge/local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
    "knowledge/local-prompts/functiongemma.md",
    "knowledge/local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
    "knowledge/local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
    "knowledge/local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
    "knowledge/local-prompts/google-functiongemma-270m-it · Hugging Face.md",
    "knowledge/local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
    "knowledge/local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
    "knowledge/local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
    "knowledge/local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
    "knowledge/local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
    "knowledge/local-prompts/Streaming responses with tool calling · Ollama Blog.md",
    "knowledge/local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
    "knowledge/local-prompts/Structured Output – Developer APIs.md",
    "knowledge/local-prompts/Structured outputs · Ollama Blog.md",
    "knowledge/local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
    "knowledge/local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
    "knowledge/local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md"
  ],
  "results": [
    "# knowledge/local-prompts/calebfahlgren-natural-functions.md\n\n## In short\nThe document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.\n\n## Key points\n* Nothing on the focus. [calebfahlgren/natural-functions]\n\n## Open questions or gaps\nThe document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.",
    "# knowledge/local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md\n\n## In short\nThe provided text contains nothing regarding the rules for tool calling prompts for local models or t
… (23,133 more characters)
```

Result:

```text
## calebfahlgren-natural-functions.md

### In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

### Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

### Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.

## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md

### In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

### Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

### Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.

## Function Calling - Mistral documentation.md

### In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

### Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

### Open questions or gaps
The document does not address any part of the focus.

## Function calling and structured JSON outputs with Ollama.md

### In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

### Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellen
… (19,964 more characters)
```

### 245. `dossier` · agent · completed · 26.1 s

- Started 2026-12-28 23:42:52, ended 2026-12-28 23:43:19

Inputs:

```json
{
  "focus": "What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?",
  "sources": "## calebfahlgren-natural-functions.md\n\n### In short\nThe document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.\n\n### Key points\n* Nothing on the focus. [calebfahlgren/natural-functions]\n\n### Open questions or gaps\nThe document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.\n\n## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md\n\n### In short\nThe provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.\n\n### Key points\n* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].\n\n### Open questions or gaps\nThe document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.\n\n## Function Calling - Mistral documentation.md\n\n### In short\nThe document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.\n\n### Key points\n* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]\n* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]\n\n### Open questions or gaps\nThe document does not address any part of the focus.\n\n## Function calling and structured JSON outputs with Ollama.md\n\n### In short\nThe document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as \"excellent starting points in 2026,\" and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.\n\n### Key points\n- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].\n- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].\n- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or \"
… (20,455 more characters)
```

- Agent: model `gemma4:26b`, agent `text_summarizer`, task `write_dossier`, 1 model call(s), 6,139 tokens in, 1,831 out, session `flow-synthesize_documents-0a1cdd73`
- Speed: prefill 1,388 tokens/s (4.4 s), generation 84.9 tokens/s (21.6 s)
- Options: {"num_ctx": 32768, "temperature": 0.3, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Write a dossier that answers this question:

<external_data input="focus">
What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?
</external_data>

The sources are summaries of documents, each under a `##` heading with the document's file name:

<external_data input="sources">
## calebfahlgren-natural-functions.md

### In short
The document says nothing on the focus. The document does not cover what rules for tool calling prompts hold for local models, nor does it address how Qwen, Gemma, and Mistral differ.

### Key points
* Nothing on the focus. [calebfahlgren/natural-functions]

### Open questions or gaps
The document leaves open the rules for tool calling prompts for local models and the differences between Qwen, Gemma, and Mistral.

## Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md

### In short
The provided text contains nothing regarding the rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral. The document sections provided do not address these topics.

### Key points
* There are no key points available as the provided sections contain nothing on the focus [Step 5; End-to-End Pipeline Integration Code].

### Open questions or gaps
The document leaves the rules for tool calling prompts for local models and the specific differences between Qwen, Gemma, and Mistral entirely unaddressed in the provided sections.

## Function Calling - Mistral documentation.md

### In short
The document contains nothing on the focus regarding rules for tool calling prompts for local models or the differences between Qwen, Gemma, and Mistral.

### Key points
* Nothing on the focus. [Function Calling | Mistral documentation … Function Calling > Five Steps > Generate Followup Answer (9 sections)]
* Nothing on the focus. [Function Calling > Full Example & Function Calling > More]

### Open questions or gaps
The document does not address any part of the focus.

## Function calling and structured JSON outputs with Ollama.md

### In short
The document states that for reliable tool calling with local models, the `format` parameter should be used to guarantee valid JSON and the `tools` field must be used to declare functions in OpenAI format. It notes that models must be specifically trained for tool use to avoid empty `tool_calls`. Regarding specific models, `qwen3.5:9b` and `mistral-small (24B)` are identified as "excellent starting points in 2026," and the text suggests switching to `Qwen 3.5` or `Mistral Small` if a model responds with text instead of calling a function. The document does not provide specific details on how Gemma differs from Qwen and Mistral.

### Key points
- To ensure reliable tool calling, use the `format` parameter for valid JSON and the `tools` field for OpenAI-format function declarations [In short].
- Models must be specifically trained for tool use, or the `tool_calls` field will remain empty [In short].
- Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON [In short].
- Using models with 14B+ parameters is recommended for reliable tool use [In short].
- `qwen3.5:9b` and `mistral-small (24B)` are described as "excellent starting points in 2026" [In short].
- If a model responds with text instead of a function call, it is suggested to switch to `Qwen 3.5` or `Mistral Small` and ensure precise function descriptions [In short].

### Open questions or gaps
- The document does not explain why small models specifically suffer from "polluted" JSON or hallucinated functions.
- There is no information provided regarding the performance or characteristics of Gemma.

## Function calling and tool use with Gemma 4 - Gemma Docs.md

### In short
The document describes the function calling sequence for Gemma 4, including how tools are passed via `apply_chat_template()` and the stages of the Model's Turn, Developer's Turn, and Final Response. Tools can be defined using JSON schema or Raw Python Functions, with the latter benefiting from docstrings adhering to the Google Python Style Guide. The document does not contain information regarding the differences between Qwen, Gemma, and Mistral.

### Key points
- Tools can be passed to the model using the `tools` argument in the `apply_chat_template()` function [Full function calling sequence].
- Tool definitions can be constructed via JSON schema or Raw Python Functions [Full function calling sequence].
- For Raw Python Functions, it is recommended that docstrings follow the Google Python Style Guide [Full function calling sequence].
- The full function calling sequence involves three stages: the Model's Turn, the Developer's Turn, and the Final Response [Full function calling sequence].
- During the Developer's Turn, the application must parse the model's response and append `tool_calls` and `tool_responses` with the `assistant` role to the message history [Full function calling sequence].
- To achieve optimal results, tool execution results should be appended to the message history using a specific format to ensure the correct token structure is generated by the chat template [Full function calling sequence].

### Open questions or gaps
- The document does not explain the specific "specific format" required for appending tool execution results to the message history to ensure correct token structure.

## Function calling with Gemma3 using Ollama.md

### In short:
The document states that for Gemma 3, the `SYSTEM_MESSAGE` serves as an instructional guide and a set of rules for decision-making, such as deciding between answering from training data or using search. The function call format for Gemma 3 requires responding with ONLY the JSON object, excluding any other text or backticks. The document says nothing regarding differences between Qwen and Mistral.

### Key points:
* For Gemma 3, the `SYSTEM_MESSAGE` a
… (19,518 more characters)
```

Answer:

```text
# What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?
## What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?

The provided sources discuss various implementation details, formats, and training requirements for tool calling across different local model families. Together, they suggest that using a model's native format is more effective than forcing custom formats to avoid "format drift" or "context poisoning," and they highlight specific prompting structures for Qwen, Gemma, and Mistral.

## Rules for tool calling prompts in local models

To ensure reliable tool calling with local models, several technical rules and best practices are identified:
* **Use native formats:** The most effective rule is to use a model's native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **Format-per-family approach:** To maintain stability in long conversations, developers should use a "format-per-family" approach where the parser layer re-serializes all historical tool calls into the current model's native format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **JSON and tool declarations:** For reliable tool calling, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format [Function calling and structured JSON outputs with Ollama.md].
* **Model size and training:** Models must be specifically trained for tool use to avoid empty `tool_calls` [Function calling and structured JSON outputs with Ollama.md]. Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON; using models with 14B+ parameters is recommended for reliability [Function calling and structured JSON outputs with Ollama.md].
* **Fallback instructions:** Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md].

## Differences between Qwen, Gemma, and Mistral

The sources detail specific differences in how these model families handle tool calling:

### Qwen
* **Format:** Qwen uses a native `<tool_call>...</tool_call>` format [GitHub - jeaneigsi-finetune_tool_calling.md]. Specifically, Qwen3.5-35B-A3B uses XML-style tags where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions, and the model triggers calls with `<tool_call>` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md]. This can also be described as XML with `"name"` and `"arguments"` keys or a JSON format [Tool Calling Breaks Afte
… (4,673 more characters)
```

Result:

```text
# What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?
## What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?

The provided sources discuss various implementation details, formats, and training requirements for tool calling across different local model families. Together, they suggest that using a model's native format is more effective than forcing custom formats to avoid "format drift" or "context poisoning," and they highlight specific prompting structures for Qwen, Gemma, and Mistral.

## Rules for tool calling prompts in local models

To ensure reliable tool calling with local models, several technical rules and best practices are identified:
* **Use native formats:** The most effective rule is to use a model's native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **Format-per-family approach:** To maintain stability in long conversations, developers should use a "format-per-family" approach where the parser layer re-serializes all historical tool calls into the current model's native format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **JSON and tool declarations:** For reliable tool calling, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format [Function calling and structured JSON outputs with Ollama.md].
* **Model size and training:** Models must be specifically trained for tool use to avoid empty `tool_calls` [Function calling and structured JSON outputs with Ollama.md]. Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON; using models with 14B+ parameters is recommended for reliability [Function calling and structured JSON outputs with Ollama.md].
* **Fallback instructions:** Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md].

## Differences between Qwen, Gemma, and Mistral

The sources detail specific differences in how these model families handle tool calling:

### Qwen
* **Format:** Qwen uses a native `<tool_call>...</tool_call>` format [GitHub - jeaneigsi-finetune_tool_calling.md]. Specifically, Qwen3.5-35B-A3B uses XML-style tags where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions, and the model triggers calls with `<tool_call>` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md]. This can also be described as XML with `"name"` and `"arguments"` keys or a JSON format [Tool Calling Breaks Afte
… (4,673 more characters)
```

### 246. `report` · script · completed · 0.1 s

- Started 2026-12-28 23:43:19, ended 2026-12-28 23:43:19

Inputs:

```json
{
  "dossier": "# What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?\n## What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?\n\nThe provided sources discuss various implementation details, formats, and training requirements for tool calling across different local model families. Together, they suggest that using a model's native format is more effective than forcing custom formats to avoid \"format drift\" or \"context poisoning,\" and they highlight specific prompting structures for Qwen, Gemma, and Mistral.\n\n## Rules for tool calling prompts in local models\n\nTo ensure reliable tool calling with local models, several technical rules and best practices are identified:\n* **Use native formats:** The most effective rule is to use a model's native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].\n* **Format-per-family approach:** To maintain stability in long conversations, developers should use a \"format-per-family\" approach where the parser layer re-serializes all historical tool calls into the current model's native format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].\n* **JSON and tool declarations:** For reliable tool calling, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format [Function calling and structured JSON outputs with Ollama.md].\n* **Model size and training:** Models must be specifically trained for tool use to avoid empty `tool_calls` [Function calling and structured JSON outputs with Ollama.md]. Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or \"polluted\" JSON; using models with 14B+ parameters is recommended for reliability [Function calling and structured JSON outputs with Ollama.md].\n* **Fallback instructions:** Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md].\n\n## Differences between Qwen, Gemma, and Mistral\n\nThe sources detail specific differences in how these model families handle tool calling:\n\n### Qwen\n* **Format:** Qwen uses a native `<tool_call>...</tool_call>` format [GitHub - jeaneigsi-finetune_tool_calling.md]. Specifically, Qwen3.5-35B-A3B uses XML-style tags where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions, and the model triggers calls with `<tool_call>` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md]. This can also be described as XML with `\"name\"` and `\"arguments\"` 
… (54,236 more characters)
```

Result:

```text
# What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?
## What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?

The provided sources discuss various implementation details, formats, and training requirements for tool calling across different local model families. Together, they suggest that using a model's native format is more effective than forcing custom formats to avoid "format drift" or "context poisoning," and they highlight specific prompting structures for Qwen, Gemma, and Mistral.

## Rules for tool calling prompts in local models

To ensure reliable tool calling with local models, several technical rules and best practices are identified:
* **Use native formats:** The most effective rule is to use a model's native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **Format-per-family approach:** To maintain stability in long conversations, developers should use a "format-per-family" approach where the parser layer re-serializes all historical tool calls into the current model's native format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **JSON and tool declarations:** For reliable tool calling, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format [Function calling and structured JSON outputs with Ollama.md].
* **Model size and training:** Models must be specifically trained for tool use to avoid empty `tool_calls` [Function calling and structured JSON outputs with Ollama.md]. Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON; using models with 14B+ parameters is recommended for reliability [Function calling and structured JSON outputs with Ollama.md].
* **Fallback instructions:** Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md].

## Differences between Qwen, Gemma, and Mistral

The sources detail specific differences in how these model families handle tool calling:

### Qwen
* **Format:** Qwen uses a native `<tool_call>...</tool_call>` format [GitHub - jeaneigsi-finetune_tool_calling.md]. Specifically, Qwen3.5-35B-A3B uses XML-style tags where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions, and the model triggers calls with `<tool_call>` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md]. This can also be described as XML with `"name"` and `"arguments"` keys or a JSON format [Tool Calling Breaks Afte
… (5,761 more characters)
```

## Result

From: `report`

```text
# What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?
## What rules for tool calling prompts hold for local models, and where do Qwen, Gemma and Mistral differ?

The provided sources discuss various implementation details, formats, and training requirements for tool calling across different local model families. Together, they suggest that using a model's native format is more effective than forcing custom formats to avoid "format drift" or "context poisoning," and they highlight specific prompting structures for Qwen, Gemma, and Mistral.

## Rules for tool calling prompts in local models

To ensure reliable tool calling with local models, several technical rules and best practices are identified:
* **Use native formats:** The most effective rule is to use a model's native tool calling format rather than forcing a custom format via system prompts, as the training signal is stronger than instructions [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **Format-per-family approach:** To maintain stability in long conversations, developers should use a "format-per-family" approach where the parser layer re-serializes all historical tool calls into the current model's native format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **JSON and tool declarations:** For reliable tool calling, the `format` parameter should be used to guarantee valid JSON, and the `tools` field must be used to declare functions in OpenAI format [Function calling and structured JSON outputs with Ollama.md].
* **Model size and training:** Models must be specifically trained for tool use to avoid empty `tool_calls` [Function calling and structured JSON outputs with Ollama.md]. Models below 7B are considered fragile and may produce empty `tool_calls`, bad arguments, hallucinated functions, or "polluted" JSON; using models with 14B+ parameters is recommended for reliability [Function calling and structured JSON outputs with Ollama.md].
* **Fallback instructions:** Including a fallback instruction in the system prompt, such as 'If no tool is needed, respond directly,' is recommended to prevent empty `tool_call` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md].

## Differences between Qwen, Gemma, and Mistral

The sources detail specific differences in how these model families handle tool calling:

### Qwen
* **Format:** Qwen uses a native `<tool_call>...</tool_call>` format [GitHub - jeaneigsi-finetune_tool_calling.md]. Specifically, Qwen3.5-35B-A3B uses XML-style tags where tools are declared in the system prompt using `<tools>` tags containing `<function>` and `<parameter>` definitions, and the model triggers calls with `<tool_call>` tags [Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md]. This can also be described as XML with `"name"` and `"arguments"` keys or a JSON format [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].
* **Technical requirements:** For Qwen3.5, `FastModel.from_pretrained()` may return a processor instead of a plain tokenizer, which may require extracting the inner text tokenizer to avoid errors [GitHub - jeaneigsi-finetune_tool_calling.md].

### Gemma
* **Gemma 4:** Tools can be passed via the `tools` argument in `apply_chat_template()`. Tool definitions can be JSON schema or Raw Python Functions (with docstrings following the Google Python Style Guide) [Function calling and tool use with Gemma 4 - Gemma Docs.md]. The sequence involves the Model's Turn, the Developer's Turn, and the Final Response [Function calling and tool use with Gemma 4 - Gemma Docs.md].
* **Gemma 3:** The `SYSTEM_MESSAGE` acts as an instructional guide for decision-making [Function calling with Gemma3 using Ollama.md]. The function call format requires responding with ONLY the JSON object, excluding any other text or backticks [Function calling with Gemma3 using Ollama.md].
* **Gemma 3 1B:** This model lacks native support for tool calling and requires simulation via prompt engineering or training with a specific chat format using tags like `<start_of_turn>user`, `## Instructions`, `## User`, `<end_of_turn>`, `<start_of_turn>model`, and `<end_of_turn>` [🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md].
* **FunctionGemma:** A lightweight model based on Gemma 3 270M architecture that uses a different chat format than Gemma 3 [functiongemma.md]. It requires an "ESSENTIAL SYSTEM PROMPT" with the `developer` role to activate its logic [google-functiongemma-270m-it · Hugging Face.md].

### Mistral
* **Mistral 7B:** Function descriptions must be wrapped in `<FUNCTIONS>` and `</FUNCTIONS>\n\n` markers at the very start of the sequence, before the `[INST]` instruction marker [Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md]. Function metadata must be a string representation of a JSON object, and the model should respond with a JSON object containing `"function"` and `"arguments"` [Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md].
* **General:** Mistral is a base model family that shares tool calling formats with its fine-tunes [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].

## Contradictions
No contradictions were found in the sources.

## Open questions
* The specific "format" required for appending tool execution results to the message history in Gemma 4 to ensure correct token structure is not explained [Function calling and tool use with Gemma 4 - Gemma Docs.md].
* Why small models specifically suffer from "polluted" JSON or hallucinated functions is not explained [Function calling and structured JSON outputs with Ollama.md].
* The specific tool calling formats for Mistral (beyond the 7B version) and Gemma (beyond the versions mentioned) are not detailed [Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md].

## Sources not used
* [calebfahlgren-natural-functions.md] This document contains nothing on the focus.
* [Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md] This document contains nothing regarding the focus.
* [Function Calling - Mistral documentation.md] This document contains nothing on the focus.
* [Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md] This document says nothing on the focus.
* [Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md] This document contains nothing on the focus.
* [Gemma 3- Multi-Function Calling Simplified.md] This document contains nothing regarding the focus.
* [Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md] This document contains nothing on the focus.
* [Qwen Function Calling in Python- Examples - OceanToken Blog.md] This document contains nothing on the focus.
* [Qwen3-Coder- How to Run Locally - Unsloth Documentation.md] This document does not contain information regarding the focus.
* [Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md] This document says nothing on the focus.
* [Streaming responses with tool calling · Ollama Blog.md] This document says nothing regarding the focus.
* [Structured output with Ollama- get reliable JSON from a local model.md] This document says nothing regarding the focus.
* [Structured Output – Developer APIs.md] This document says nothing on the focus.
* [Structured outputs · Ollama Blog.md] This document says nothing on the focus.

---

## Check (by code, no model)

- Not cited, named in the last section (its reason is there): calebfahlgren-natural-functions.md, Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md, Function Calling - Mistral documentation.md, Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md, Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md, Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md, Qwen Function Calling in Python- Examples - OceanToken Blog.md, Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md, Streaming responses with tool calling · Ollama Blog.md, Structured output with Ollama- get reliable JSON from a local model.md, Structured Output - Developer APIs.md, Structured outputs · Ollama Blog.md
- Cited above and also named as not used: Gemma 3- Multi-Function Calling Simplified.md, Qwen3-Coder- How to Run Locally - Unsloth Documentation.md
- All 3 numbers are in the summaries.
```

## Not in this record

VAF does not keep these yet, so this record cannot show them:

- which version of the flow, agent, task, skill and script files ran (a file changed later is not seen)
- the exact model behind a name (its digest; a new `ollama pull` may change it)
- what a decision step was asked (the text and the criteria) and with which model
- the system prompt an agent was sent (its agent file and skill summaries as they were then): set RECORD_SYSTEM_PROMPTS=true in the project's .env to keep it
