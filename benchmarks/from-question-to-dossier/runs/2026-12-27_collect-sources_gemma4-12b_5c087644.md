# Run record: Collect sources

| | |
|---|---|
| Flow | Collect sources (`collect_sources`) |
| Run | `5c087644-4e21-4238-bfbc-148bd21df2f1` |
| Status | **completed** |
| Started | 2026-12-27 11:53:45 |
| Last change | 2026-12-27 11:59:35 (5 min 49 s) |
| Session | `flow-collect_sources-49fe3efa` |
| Record made | 2026-12-27 12:00:20 |

## Summary

- 113 step(s), 27 agent call(s) with `gemma4:12b`
- 78 tool call(s), 24 with an approval decision
- 1 answer(s) of a person

## Inputs

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "queries": [
    "Gemma function calling system prompt guide",
    "Qwen tool calling prompt format",
    "Ollama tool calling best practices",
    "Mistral function calling system prompt",
    "local LLM structured output JSON prompt",
    "small language model agent prompting"
  ],
  "folder": "local-prompts"
}
```

## Steps

### 1. `search` · loop · completed · 8.8 s

- Started 2026-12-27 11:53:45, ended 2026-12-27 11:53:54

### 2. `search[0].web` · tool · completed · 1.5 s

- Started 2026-12-27 11:53:45, ended 2026-12-27 11:53:47

Inputs:

```json
{
  "query": "Gemma function calling system prompt guide",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:45 | `websearch` | {"query": "Gemma function calling system prompt guide", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "Function calling with Gemma3 using Ollama \| by Arjun Prabhulal", "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6", "snippet": "Step 6 : Define the System Prompt and Function Call Format and Search Function. Step 7 : Chat flow from UI Interface (gradio) to LLM.Implementation Guide. Let’s go through a step by step breakdown of enabling function calling with Gemma3."}, {"title": "function-calli… |

Result:

```json
{
  "results": [
    {
      "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
      "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
      "snippet": "Step 6 : Define the System Prompt and Function Call Format and Search Function. Step 7 : Chat flow from UI Interface (gradio) to LLM.Implementation Guide. Let’s go through a step by step breakdown of enabling function calling with Gemma3."
    },
    {
      "title": "function-calling-with-hf.ipynb - Colab",
      "url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-with-hf.ipynb",
      "snippet": "FunctionGemma is a specialized version of the Gemma 3 270M model, trained specifically for function calling improvements.This specific system prompt instructs the model that it has permission and capability to perform function calling."
    },
    {
      "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
      "url": "https://gemma.ai/get-started/capabilities/function-calling/",
      "snippet": "Build agentic workflows with Gemma 4 native tool calling and structured function schemas in Hugging Face Transformers.This guide shows the process of using Gemma 4 within the Hugging Face ecosystem. Install Python packages¶."
    },
    {
      "title": "google/functiongemma-270m-it · Hugging Face",
      "url": "https://huggingface.co/google/functiongemma-270m-it",
      "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format."
    },
    {
      "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
      "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
      "snippet": "print(format_prompt(system_prompt, question)) #. Load the fine-tuned model with LoRA weights model_lora, tokenizer = load( \"mlx-community/gemma-3-1b-it-bf16\", adapter_path=\".adapters2\", # Use directiory where safetensors are stored argument for LoRA weights )."
    },
    {
      "title": "Gemma 3: Multi-Function Calling Simplified | Sridhar Sampath's Tech",
      "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
      "snippet": "In this guide, we’ll build a dynamic multi-function calling system using Gemma 3 running locally with Ollama. You’ll learn how to: Perform real-time search using Serper.dev Translate text to different languages dynamically using MyMemory API..."
    },
    {
      "title": "functiongemma",
      "url": "https://ollama.com/library/functiongemma",
      "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function callin
… (541 more characters)
```

### 3. `search[1].web` · tool · completed · 0.9 s

- Started 2026-12-27 11:53:47, ended 2026-12-27 11:53:48

Inputs:

```json
{
  "query": "Qwen tool calling prompt format",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:47 | `websearch` | {"query": "Qwen tool calling prompt format", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "ggufvault/Qwen3-4B-i1-GGUF · Hugging Face", "url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF", "snippet": "Run ggufvault/Qwen3-4B-i1-GGUF on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done. Paste one of these prompts into your coding agentPrompt format with Tool / Function Calling."}, {"title": "Qwen3-Coder: How to Run Locally \| Unsloth Documentation", "url": "https://unsloth.ai/docs… |

Result:

```json
{
  "results": [
    {
      "title": "ggufvault/Qwen3-4B-i1-GGUF · Hugging Face",
      "url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF",
      "snippet": "Run ggufvault/Qwen3-4B-i1-GGUF on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done. Paste one of these prompts into your coding agentPrompt format with Tool / Function Calling."
    },
    {
      "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
      "url": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
      "snippet": "Chat template/prompt format with newlines un-rendered. Chat template for tool calling (Getting the current temperature for San Francisco). More details here for how to format tool calls."
    },
    {
      "title": "GitHub - jeaneigsi/finetune_tool_calling · GitHub",
      "url": "https://github.com/jeaneigsi/finetune_tool_calling",
      "snippet": "Dataset format.No custom parser needed. vLLM, SGLang, and Ollama handle Qwen's native tool-calling format (...) automatically. The XML parser in normalize_prediction() is only for offline evaluation. ClearML observability."
    },
    {
      "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You...",
      "url": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf",
      "snippet": "Every LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways. Problem 1: Format Drift. You define a nice clean tool calling format in your system prompt."
    },
    {
      "title": "Streaming responses with tool calling · Ollama Blog",
      "url": "https://ollama.com/blog/streaming-tool",
      "snippet": "Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.An example of Ollama using the weather tool to answer the prompt What is the weather today in Toronto?"
    },
    {
      "title": "Qwen Function Calling in Python: Examples | OceanToken Blog",
      "url": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python",
      "snippet": "What Alibaba documents for Qwen tool callingStreaming tool calls without broken JSONWhat breaks in Qwen tool calling"
    },
    {
      "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling",
      "url": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api",
      "snippet": "Call Qwen/Qwen3.7-Max on OneInfer /v1/chat/completions via DeepInfra with 1M context, text and image inputs, reasoning, and tool calling.Qwen/Qwen3.7-Max. Alibaba Cloud’s flagship Qwen 3.7 model on DeepInfra for frontier reasoning, coding, and 1M-context agentic workflows."
    },
    {
      "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
      "url": "https://aiindigo.com/tutorials/getting-starte
… (252 more characters)
```

### 4. `search[2].web` · tool · completed · 1.1 s

- Started 2026-12-27 11:53:48, ended 2026-12-27 11:53:49

Inputs:

```json
{
  "query": "Ollama tool calling best practices",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:48 | `websearch` | {"query": "Ollama tool calling best practices", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "Tool calling - Ollama", "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cIpJ3R2UPYEvjQS0B1z0mU-91Fh-2-448i3nENkp0XkaphFvX2Ry1iJ9OEXauKFxU9LN7jyyW8BDCDUdEBQegfnq8F9wx2dTY4Q93y27Gwcbn_Fk62k4gM", "snippet": "November 12, 2026 - It also might help to tell the model that it is in a loop and can make multiple tool calls."}, {"title": "Ollama Tool Calling: How It Works, Models, … |

Result:

```json
{
  "results": [
    {
      "title": "Tool calling - Ollama",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cIpJ3R2UPYEvjQS0B1z0mU-91Fh-2-448i3nENkp0XkaphFvX2Ry1iJ9OEXauKFxU9LN7jyyW8BDCDUdEBQegfnq8F9wx2dTY4Q93y27Gwcbn_Fk62k4gM",
      "snippet": "November 12, 2026 - It also might help to tell the model that it is in a loop and can make multiple tool calls."
    },
    {
      "title": "Ollama Tool Calling: How It Works, Models, Fixes (2026) | Refusal Rate",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgg4lFN1ZgU1GmWGYmGCO9N5JoV25XNwQB2uOyXRtorGsbuhoe0OA1y12zjlrgCDrkuDljVbIk0giAEbl5_oBD3OWaaubSBZBK5kjh-bLh0NKIYQXZnmGFNZJ6QCdnhXIKJXCIzSGsL5If6mbJdHBGcYUAzda6v7lF2nWmblH-wo",
      "snippet": "November 2, 2026 - Raise the context window. Ollama defaults to 4k tokens under 24 GiB VRAM, and its docs recommend at least 64k for agents and coding tools."
    },
    {
      "title": "Tool Calling avec Ollama : créer un agent IA local en Python",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIhssYowudXM-0EJwwRTOr0Akxcrxlf3q1GPDh5SLIwrYaT9Vcxg8OUzIPhnv56QgIcqUliXcmVHM2MSRvdIlZ8ad5_H7QeLxP0bQbtCoz_yNLQ193IxvUBny5S-LGF8Ga_tUFwaVnD_zXAV6If1PrF3Y_R_WtiiBKrabQFlmselDgsP5QFkqgs4E37y9rxjMzMEIK00KihDDjSid3VkYb146it0migQj66_eliq-6v9f3CQ",
      "snippet": "November 11, 2026 - …(\"Hello\"), an LLM may decide to call a tool anyway. Add to the system prompt: \"Only use a tool if it is necessary to answer.\""
    },
    {
      "title": "Ollama tool calling | IBM",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIh7X1hRJnFqN7AqJ05xmRgeCcR0zY1FC4M04ZknV5zc9hhP0C-GeXv_hqhawETWp27dtsLStPhNbOa2ZCmQQO2Z8JPgQFNJJh3dlBXddZXydy_DIyz0b2LUSHvPTXg35j3fjqJi_M8Soa1MvzfHiLF_xjL1kBUucxv8fQnl3sGb1A0oRIT2qlelGt8TV-7V2h447pYSYOA4dGBg",
      "snippet": "July 23, 2026 - Now its time to pass user input to ollama and have it return the results of the tool calls."
    },
    {
      "title": "Ollama Tool Calling Guide: Build AI Agents with Local LLMs | Local AI Master",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiAUvs2IBCrTAucwjgohaksOCNb-ZteI-cxtn6p6mJKvBlsq_2oex8C1E2hHFcB-SJY0VX0U7T8FPSnKBrioFs9n5SPEgvsZAOcQ8oX66V2tqMo0jNpAW-O0oAihNNahBAk2Bo1LAqmfTErEEKXgQ7bvKkJXlN-J6YYVEhovDv2gy9w0CjQXmPEVBN2cI",
      "snippet": "March 19, 2026 - Ollama tool calling (function calling) lets your local LLM interact with external tools — search the web, query databases…"
    },
    {
      "title": "Tool Calling and Function Execution | ollama/ollama | DeepWiki",
      "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiZoXzIzSzDhjtPmKiAHAEJNp10vFuENxk7h0MYO7d1i9O0GCLxIMhOJNQe8jQeShAMYLozSxWYJTae-4rOFWb0pLO5aIb_Myj1utp_6sPO6QS3T6VcJhP3wxUaBFRnxwCjdhEYdd_JPivDN5aU-cLji60sNocj-CKvd7OrN0sgO4t_DzO3F2k1YfVFnbjI61pvRU8e5Q2pVUhfCRhiAI",
      "snippet": "November 25, 2026 - This page documents how Ollama implements tool calling (function calling) capabilities, allowing models 
… (1,026 more characters)
```

### 5. `search[3].web` · tool · completed · 2.2 s

- Started 2026-12-27 11:53:49, ended 2026-12-27 11:53:51

Inputs:

```json
{
  "query": "Mistral function calling system prompt",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:49 | `websearch` | {"query": "Mistral function calling system prompt", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "Function Calling \| Mistral documentation", "url": "https://docs.mistral.ai/inference/conversations/function-calling", "snippet": "Connect Mistral models to your own functions and APIs, and follow the five steps of a function calling exchange.At a glance, there are five main steps with function calling: 1. Developer: Specify Functions/Tools, and a System Prompt (optional)."}, {"title": "System prompt: disciplined function calling for Mist… |

Result:

```json
{
  "results": [
    {
      "title": "Function Calling | Mistral documentation",
      "url": "https://docs.mistral.ai/inference/conversations/function-calling",
      "snippet": "Connect Mistral models to your own functions and APIs, and follow the five steps of a function calling exchange.At a glance, there are five main steps with function calling: 1. Developer: Specify Functions/Tools, and a System Prompt (optional)."
    },
    {
      "title": "System prompt: disciplined function calling for Mistral... — AIpollon",
      "url": "https://aipollon.com/prompts/mistral-function-calling-discipline",
      "snippet": "System prompt for a Mistral agent using native function calling. Your JSON schemas constrain the shape of a call; this constrains the judgment — when to call, how to fill arguments, and what to do with results."
    },
    {
      "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
      "url": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
      "snippet": "Run Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done. Paste one of these prompts into your coding agent: Fine-tune on my dataset."
    },
    {
      "title": "Mistral-7B fine tuned for function calling",
      "url": "https://ollama.com/calebfahlgren/natural-functions",
      "snippet": "Setting System Prompt with Function Definition.Fixing Function Calls on Errors."
    },
    {
      "title": "Mistral Function Calling",
      "url": "https://lzwjava.com/notes/2025-02-26-mistral-function-en",
      "snippet": "def call_mistral_api(prompt, model=\"mistral-small-2501\", use_function_calling=False): api_key = os.environ.get(\"MISTRAL_API_KEY\") if not api_key: print(\"Error: MISTRAL_API_KEY environment variable not set.\") return None.return tool_calls # Return the tool calls for processing."
    },
    {
      "title": "Function-Calling-Mistral-7B/function_calling_open_source.py at...",
      "url": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py",
      "snippet": "Function Calling Mistral 7B. Learn how to make functions call for open source LLMs."
    },
    {
      "title": "Mistral Function Calling: Integrate Your Application to AI - YouTube",
      "url": "https://www.youtube.com/watch?v=2fMh7o_QYzo",
      "snippet": "Learn to innovate with Mistral's function calling feature. Enhance your applications with real-time data capabilities. Get ahead in your AI and development skills with practical examples."
    },
    {
      "title": "Getting Started with Mistral - DeepLearning.AI",
      "url": "https://learn-dev.deeplearning.ai/courses/getting-started-with-mistral/lesson/5/function-calling",
      "snippet": "Function calling allows Mistral Models to connect to external tools, making it easy for you to build applications catering to specific use cases and practical p
… (127 more characters)
```

### 6. `search[4].web` · tool · completed · 2.0 s

- Started 2026-12-27 11:53:51, ended 2026-12-27 11:53:53

Inputs:

```json
{
  "query": "local LLM structured output JSON prompt",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:51 | `websearch` | {"query": "local LLM structured output JSON prompt", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "Structured outputs · Ollama Blog", "url": "https://ollama.com/blog/structured-outputs", "snippet": "Ollama now supports structured outputs making it possible to constrain a model's output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs."}, {"title": "Structured output with Ollama: get reliable JSON from a local model", "url": "https://runitlocal.io/l… |

Result:

```json
{
  "results": [
    {
      "title": "Structured outputs · Ollama Blog",
      "url": "https://ollama.com/blog/structured-outputs",
      "snippet": "Ollama now supports structured outputs making it possible to constrain a model's output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs."
    },
    {
      "title": "Structured output with Ollama: get reliable JSON from a local model",
      "url": "https://runitlocal.io/learn/structured-output-json-with-ollama",
      "snippet": "Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips."
    },
    {
      "title": "Guaranteed JSON from a Local LLM: Pydantic, the... — Kjarni Blog",
      "url": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/",
      "snippet": "Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key."
    },
    {
      "title": "LLM Structured Output JSON: Schema, Tools, or Prompt",
      "url": "https://walterpinem.com/llm-structured-output-json/",
      "snippet": "LLM structured output JSON three ways on Claude and OpenAI: schema mode, strict tool use, and prompting, with Pydantic code and the failures of each one.Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask."
    },
    {
      "title": "Designing a Markdown Pipeline to Convert Local LLM... - MINOWORKS",
      "url": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/",
      "snippet": "Table of Contents3. Step 1: Local LLM REST API Streaming Client4. Step 2: Structured Outputs & JSON Schema Extraction Prompt"
    },
    {
      "title": "Structured Output – Developer APIs | LM Studio",
      "url": "https://lmstudio.ai/docs/developer/openai-compat/structured-output",
      "snippet": "Structured Output. Enforce LLM response formats using JSON schemas.To use LM Studio programmatically from your own code, run LM Studio as a local server. You can turn on the server from the \"Developer\" tab in LM Studio, or via the lms CLI"
    },
    {
      "title": "Function calling and structured JSON outputs with Ollama",
      "url": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/",
      "snippet": "Make a local LLM call functions and guarantee valid JSON outputs with Ollama. API tools format, JSON schemas, compatible models, and…Important: keep an explicit instruction in the prompt describing the expected fields; otherwise, the model will invent a structure."
    },
    {
      "title": "LangChain ChatOllama: Local LLMs in LangChain... | DevShelfHub",
      "url": "https://www.devshelfhub.com/tutorials/run-llms-local
… (305 more characters)
```

### 7. `search[5].web` · tool · completed · 1.0 s

- Started 2026-12-27 11:53:53, ended 2026-12-27 11:53:54

Inputs:

```json
{
  "query": "small language model agent prompting",
  "max_results": 8
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:53 | `websearch` | {"query": "small language model agent prompting", "max_results": 8} | not needed | yes | <external_data tool="websearch"> {"results": [{"title": "Small Language Models for Agentic AI in 2026: SLM Lineup + Build Guide", "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxIzRi5o-clepP6d_j4ENqP7-g5RMFcQJBLVqhXZmhCxRPvQAa7xBi_Rb6rR-ZwdBDAFKOtEoVXCY9zjkGhN4Cf9Vdj6Xfor9KsoXrn1bz4bEQVvSiMu7TdFU4d6r5KHNIXVn2FAgdkG", "snippet": "October 15, 2026 - Chain-of-Thought (CoT) prompting can still help SLMs on multi-step reasoning."},… |

Result:

```json
{
  "results": [
    {
      "title": "Small Language Models for Agentic AI in 2026: SLM Lineup + Build Guide",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxIzRi5o-clepP6d_j4ENqP7-g5RMFcQJBLVqhXZmhCxRPvQAa7xBi_Rb6rR-ZwdBDAFKOtEoVXCY9zjkGhN4Cf9Vdj6Xfor9KsoXrn1bz4bEQVvSiMu7TdFU4d6r5KHNIXVn2FAgdkG",
      "snippet": "October 15, 2026 - Chain-of-Thought (CoT) prompting can still help SLMs on multi-step reasoning."
    },
    {
      "title": "16 Ways to make a Small Language Model think bigger | developers",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gY6fEb6uDaJYacvq79om4PVwkjPNI801BldDv-T24rWOOxxjVfrZaxHkmWJmZgcuL0Fvl_FAobhblPw9-_E86_f6CJnkAEjE5YdH3o3pTzLlKWISiL5WXWu9YejO-48FV46H0AyNwE9rR-ill_SBNofFo3YtFpO2NOpOOSavOcegGLCwYBZPW19zvc3pJVYtbL5nNtQn_gheIUS1M2A2KJxEKRI6oA2Ow2iJAw",
      "snippet": "April 20, 2026 - Explore 16 agent-reasoning strategies that let small language models solve harder problems through structured prompting, branching…"
    },
    {
      "title": "granite-agent-cookbook/model_prompting_best_practices.md at main · ibm-granite-community/granite-agent-cookbook · GitHub",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gk6E1rPThuiL0OO-dcaJbipPCoeWO75uPVM2wHYo7OhYZu18-bF0VnvziYkg8UbtxtzaoGuZboqnOtHrkgx4SA59QW_0feudjgyPHrfMYzZztERXs9661SlV-069KrOq-aWVsslJiNi4e0qS6HG3zvOcPlarDh7yb3KssQRkYvEda43fCzeSnZWwhg2RRwXuT86WtCNO0aos_jT3Dp7HlLyRYBk6kU0CN3CkDAxHj9LrgnHD0IKFnrCF4KUjCP4I",
      "snippet": "Few-shot prompting provides concrete examples that demonstrate desired behavior patterns. This is particularly effective for smaller models that…"
    },
    {
      "title": "Prompt engineering: Big vs. small prompts for AI agents | Red Hat Developer",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_g_8khA_OiAPkwszIi2irDkYhsSyPjh1i_ZfDxA20FKnLziZ4L5Z3zyc660UVFydDb3UeNq107CyNgBtklRFXauCOm_XDpREKz1KRkaP2AIUL7_s7v1V2i0OuyOaiF_5FI1RVGMW2TWt59TXStjOKfNhZLBGgocsMUH-sOGbjyrCC-8K6FRe4Y03mLIw-qfth0a9wgF57a_rCGNTgjshLob5wtzWMlvZX3p9ZtqWl-QSh5bfKMQa1AA",
      "snippet": "May 18, 2026 - One key advantage of using the small prompt approach is that you might be able to implement your use case with a smaller model."
    },
    {
      "title": "Building AI Agents with Local Small Language Models - MachineLearningMastery.com",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hNz70nuJ-dj8nJ-_jOcEXBU3cSvF22TLzrAPFMfxwygp-JyPMIOkqk-Hv8135v1oIzj3ZqbMMmzbUXWqBihsi9QeTYm6dhpMVhCs3p4hrkPs3LHr9W9DRX5H7lY3ayk3aOVly7V-g9dzaMVuS2xno2yiJbZyPRGOBVlub1sE16rAEimB8wnvF1Bd_LYk2w92C8RfAuEQUeq7xuXVXn6jjKvY88zzqWFCAVXXBw",
      "snippet": "April 23, 2026 - …and excuted succesffully from langchain_ollama import ChatOllama # This local model works with direct prompting in this environment."
    },
    {
      "title": "Small Language Models in Agentic AI: Master Prompt v2.0 - Digital Thought Disruption",
      "url": "/go/v1/ATZfjmK4Or97azDuDAGmE
… (1,486 more characters)
```

### 8. `candidates` · script · completed · 0.1 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:54

Inputs:

```json
{
  "searches": [
    {
      "results": [
        {
          "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
          "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
          "snippet": "Step 6 : Define the System Prompt and Function Call Format and Search Function. Step 7 : Chat flow from UI Interface (gradio) to LLM.Implementation Guide. Let’s go through a step by step breakdown of enabling function calling with Gemma3."
        },
        {
          "title": "function-calling-with-hf.ipynb - Colab",
          "url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-with-hf.ipynb",
          "snippet": "FunctionGemma is a specialized version of the Gemma 3 270M model, trained specifically for function calling improvements.This specific system prompt instructs the model that it has permission and capability to perform function calling."
        },
        {
          "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
          "url": "https://gemma.ai/get-started/capabilities/function-calling/",
          "snippet": "Build agentic workflows with Gemma 4 native tool calling and structured function schemas in Hugging Face Transformers.This guide shows the process of using Gemma 4 within the Hugging Face ecosystem. Install Python packages¶."
        },
        {
          "title": "google/functiongemma-270m-it · Hugging Face",
          "url": "https://huggingface.co/google/functiongemma-270m-it",
          "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format."
        },
        {
          "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
          "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
          "snippet": "print(format_prompt(system_prompt, question)) #. Load the fine-tuned model with LoRA weights model_lora, tokenizer = load( \"mlx-community/gemma-3-1b-it-bf16\", adapter_path=\".adapters2\", # Use directiory where safetensors are stored argument for LoRA weights )."
        },
        {
          "title": "Gemma 3: Multi-Function Calling Simplified | Sridhar Sampath's Tech",
          "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
          "snippet": "In this guide, we’ll build a dynamic multi-function calling system using Gemma 3 running locally with Ollama. You’ll learn how to: Perform real-time search using Serper.dev Translate text to different languages dynamically using MyMemory API..."
        },
        {
          "title": "functiongemma",
          "url": "https://ollama.com/library/functiongemma",
          "snippet": "Built on 
… (19,827 more characters)
```

Result:

```json
[
  {
    "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
    "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
    "snippet": "Step 6 : Define the System Prompt and Function Call Format and Search Function. Step 7 : Chat flow from UI Interface (gradio) to LLM.Implementation Guide. Let’s go through a step by step breakdown of enabling function calling with Gemma3."
  },
  {
    "title": "function-calling-with-hf.ipynb - Colab",
    "url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-with-hf.ipynb",
    "snippet": "FunctionGemma is a specialized version of the Gemma 3 270M model, trained specifically for function calling improvements.This specific system prompt instructs the model that it has permission and capability to perform function calling."
  },
  {
    "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
    "url": "https://gemma.ai/get-started/capabilities/function-calling/",
    "snippet": "Build agentic workflows with Gemma 4 native tool calling and structured function schemas in Hugging Face Transformers.This guide shows the process of using Gemma 4 within the Hugging Face ecosystem. Install Python packages¶."
  },
  {
    "title": "google/functiongemma-270m-it · Hugging Face",
    "url": "https://huggingface.co/google/functiongemma-270m-it",
    "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format."
  },
  {
    "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
    "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
    "snippet": "print(format_prompt(system_prompt, question)) #. Load the fine-tuned model with LoRA weights model_lora, tokenizer = load( \"mlx-community/gemma-3-1b-it-bf16\", adapter_path=\".adapters2\", # Use directiory where safetensors are stored argument for LoRA weights )."
  },
  {
    "title": "Gemma 3: Multi-Function Calling Simplified | Sridhar Sampath's Tech",
    "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
    "snippet": "In this guide, we’ll build a dynamic multi-function calling system using Gemma 3 running locally with Ollama. You’ll learn how to: Perform real-time search using Serper.dev Translate text to different languages dynamically using MyMemory API..."
  },
  {
    "title": "functiongemma",
    "url": "https://ollama.com/library/functiongemma",
    "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format
… (18,133 more characters)
```

### 9. `fetch` · loop · completed · 4.4 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "failed_iterations": 18,
  "on_error": "collect"
}
```

### 10. `fetch[0].scrape` · tool · completed · 1.1 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Function calling with Gemma3 using Ollama Function Calling allows model to act as a bridge between natural language and real-world actions and data. ## Introduction In this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or P… |

Result:

`````text
# Function calling with Gemma3 using Ollama

Function Calling allows model to act as a bridge between natural language and real-world actions and data.


## Introduction

In this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.

## What is Function Calling ?

**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.

**Primary Use Case of Function calling :-**

- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).
- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.
- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.

## Implementation Guide

Let’s go through a step by step breakdown of enabling function calling with Gemma3

### Step-by-Step Breakdown

Below decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).

## Pre-Requisites

Before diving into the code , please ensure following pre-requisires are met in local computer

- **Python 3.8+**
- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo
- **Serper.dev**API key for Google Search

**Step 1: Setting up environment**

First , let’s create a virtual environment

```
   python -m venv venv
   source venv/bin/activate  
```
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
```
**Step 2 : Set up Environment variable**

For **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month

`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**

- Install Ollama from https://ollama.ai/

2. Pull the Gemma3 model

`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**

Use Pydantic to define structured inputs and outputs for search and function calls:

```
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
     
… (4,375 more characters)
`````

### 11. `fetch[1].scrape` · tool · completed · 0.9 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-with-hf.ipynb",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-w… | not needed | yes | <external_data tool="scrape_website"> Sign in </external_data> |

Result:

```text
Sign in
```

### 12. `fetch[2].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:54

Inputs:

```json
{
  "url": "https://gemma.ai/get-started/capabilities/function-calling/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://gemma.ai/get-started/capabilities/function-calling/", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Tool calling¶ When using a generative artificial intelligence (AI) model such as Gemma, you may want to use the model to operate programming interfaces in order to complete tasks or answer questions. Instructing a model by defining a programming interface and then making a request that uses that interface is called *function calling* or *tool calling*. Important *A Gemma model cannot execute code on its own.* When you generate code with function calling, … |

Result:

````text
# Tool calling¶

When using a generative artificial intelligence (AI) model such as Gemma, you
may want to use the model to operate programming interfaces in order to complete
tasks or answer questions. Instructing a model by defining a programming
interface and then making a request that uses that interface is called *function
calling* or *tool calling*.

Important

*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.

This guide shows the process of using Gemma 4 within the Hugging Face ecosystem.

## Install Python packages¶

Install the Hugging Face libraries required for running the Gemma model and making requests.

```
# Install PyTorch & other libraries
pip install torch accelerate
# Install the transformers library
pip install "transformers>=5.10.1"
```
## Load Model¶

Use the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:

```
MODEL_ID = "google/gemma-4-E2B-it"
from transformers import AutoProcessor, AutoModelForMultimodalLM
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")
processor = AutoProcessor.from_pretrained(MODEL_ID)
```
## Passing Tools¶

You can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:

- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).
- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.

Below is the example with the JSON schema.

```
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
streamer
… (5,073 more characters)
````

### 13. `fetch[3].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:54

Inputs:

```json
{
  "url": "https://huggingface.co/google/functiongemma-270m-it",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://huggingface.co/google/functiongemma-270m-it", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> ### Run this model with HF Jobs Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done. Paste one of these prompts into your coding agent: #### Fine-tune on my dataset Use HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn … |

Result:

```text
### Run this model with HF Jobs

Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.

### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="google/functiongemma-270m-it") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("google/functiongemma-270m-it") model = AutoModelForCausalLM.from_pretrained("google/functiongemma-270m-it", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings
-  vLLM  How to use google/functiongemma-270m-it with vLLM: ##### Install from pip and serve model`# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "google/functiongemma-270m-it" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Dockerdocker model run hf.co/google/functiongem
… (5,073 more characters)
```

### 14. `fetch[4].scrape` · tool · completed · 0.8 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof", "max_chars":… | not needed | yes | <external_data tool="scrape_website"> # 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent ### 🛠️ The Magic of Small-Scale LLMs: My Personal Journey There’s something irresistibly magical about small-sized LLMs. Maybe it’s their open-source freedom, or the thrill of running powerful AI on nothing more than your trusty laptop. To me, they’re the Linux of the AI world—quietly disruptive, deeply empowering, and endlessly hackable. I don’t know how many developers are truly exploring these nimb… |

Result:

```text
# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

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

### 🌟 What is Gemma 3?

Gemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 delivers exceptional capabilities—efficient, scalable, and ready for real-world use.

Powered by cutting-edge transformer architectures and optimized training workflows, Gemma 3 strikes a great balance between power and accessibility. Its design supports parameter-efficient fine-tuning techniques like LoRA and QLoRA, allowing even resource-constrained environments—like a modern laptop—to train and deploy custom AI models.

You can easily test drive Gemma 3 directly in your browser via Google AI Studio: 👉 Try Gemma 3 on Google AI Studio

### 🧩What Are Tool-Calling Agents, Really?

Let’s demystify tool-calling agent behavior for a bit. When we talk about agent-based systems, they typically evolve through five levels of complexity:

          
      


At Level 1, things are relatively straightforward: you have an LLM that follows instructions and calls external tools in a loop. It’s like giving a smart intern access to a calculator—they follow you
… (5,073 more characters)
```

### 15. `fetch[5].scrape` · tool · completed · 0.9 s

- Started 2026-12-27 11:53:54, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:54 | `scrape_website` | {"url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama", "max_chars":… | not needed | yes | <external_data tool="scrape_website"> # 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama 🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling ## 📘 Introduction **Function Calling** allows AI models to not just answer questions, but **interact with external tools** — APIs, databases, or scripts — enabling **real-world actions from natural language**. In this guide, we’ll build a **dynamic mult… |

Result:

```text
# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling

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

## 🖼️ System Architecture Overview

| Component | Function | 
| Frontend | Gradio Interface | 
| LLM | Gemma 3 (1B) via Ollama | 
| Functions | Search, Translate, Weather, General Queries | 
| Backend | Python APIs and JSON Parsing | 

Below is the **dynamic flow** for handling user queries in our system — showcasing how **Gemma 3** decides between internal knowledge and triggering external functions like Search, Translation, or Weather retrieval.

### Functions
… (5,073 more characters)
```

### 16. `fetch[6].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://ollama.com/library/functiongemma",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://ollama.com/library/functiongemma", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> 264.6K Downloads Updated 1 year ago ollama run functiongemma Requires Ollama v0.13.5 or later FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access t… |

Result:

````text
264.6K Downloads Updated 1 year ago

ollama run functiongemma

Requires Ollama v0.13.5 or later


FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.

FunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.

Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.

Furthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.

Run the python example with `uv run tool.py`

```
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "ollama",
#     "rich",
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
```
Run the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`

```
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
      p
… (2,345 more characters)
````

### 17. `fetch[7].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://blogs.novita.ai/gemma-3-27b-function-calling/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://blogs.novita.ai/gemma-3-27b-function-calling/", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> #### Key Highlights **Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**. **Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation. Combined with Gemma 3 27B’s **multimodal capabilities**, Function Callin… |

Result:

```text
#### Key Highlights

**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.

**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.

Combined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.

**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.

## What is Gemma 3 27B?

### Release Date

March 12, 2025

### Model Size

27 billion parameters

### Open Source

Yes (released by Google)

### Language Support

Over 140 languages

### Training Data

14 trillion tokens

### Strengths

Math, coding, instruction following

### Multimodal Capability

Yes (processes images and text, outputs text)

### Context Window

128K tokens

### Gemma 3 27B Multimodal Capability Test

**Prompt:** Tell me how many times the elo score increased from gemma 2 27b to gemma 3 27b?

From Google

**Output:** Accurately identified the numbers but did not calculate the multiples as instructed by the prompt; instead, only calculated the difference.

Based on the image, here’s the calculation:


Gemma 2 27B Elo score:1220
Gemma 3 27B Elo score:1338

Increase:1338 - 1220 = 118The Elo score increased by

118points from Gemma 2 27B to Gemma 3 27B.

### Gemma 3 27B Benchmark

| Benchmark | Gemma 3 27B | DeepSeek R1 | LLaMA 3.3 70B | 
|---|---|---|---|
| LMSys Elo Score | 1339 | ~1360 | ~1260 | 
| MMLU-Pro | 67.5 | 84.0 | 66.4 | 
| LiveCodeBench | 29.7 | 65.9 | ~29 | 
| GPQA Diamond | 42.4 | 71.5 | 50.5 | 
| MATH | 69.0 | 97.3 | 77.0 | 

From Hugging Face

## What problems can be solved by combining Multimodal Models with Function Calling?

### Problem 1

Handling large files with limited resources

Although LLMs can directly process images or videos, handling large files (e.g., long videos or high-resolution images) can consume significant resources and may exceed the model’s context window.

**Function Calling Role:** Distribute complex or resource-heavy tasks to external systems, allowing the LLM to focus on coordinating and integrating results.

### Problem 2

Expanding capabilities for specific functionalities

LLMs are primarily focused on understanding and generating content, but in certain scenarios, users may need more specific functionalities (e.g., chart generation, image editing, video trimming) that go beyond the LLM’s built-in capabilities.

**Function Calling Role:** Expand the L
… (5,072 more characters)
```

### 18. `fetch[8].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:55

Inputs:

```json
{
  "url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> #### iMatrix & iQuants (-i1-GGUF) Collection Dedicated importance-matrix (iMatrix / IQ*) quantizations (-i1-GGUF). Pure iQuants separated from standard K-quant repos. • 164 items • Updated • 1 How to use ggufvault/Qwen3-4B-i1-GGUF with llama.cpp: curl -LsSf https://llama.app/install.sh \| sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufva… |

Result:

````text
#### iMatrix & iQuants (-i1-GGUF)

 Collection

Dedicated importance-matrix (iMatrix / IQ*) quantizations (-i1-GGUF). Pure iQuants separated from standard K-quant repos. • 164 items • Updated  •  1

How to use ggufvault/Qwen3-4B-i1-GGUF with llama.cpp:

curl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

winget install llama.cpp # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

git clone https://github.com/ggml-org/llama.cpp.git cd llama.cpp cmake -B build cmake --build build -j --target llama-app # Start a local OpenAI-compatible server with a web UI: ./build/bin/llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: ./build/bin/llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

docker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Ollama:

ollama run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Pi:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

```
# Install Pi:
npm install -g @earendil-works/pi-coding-agent
# Add to ~/.pi/agent/models.json:
{
  "providers": {
    "llama-cpp": {
      "baseUrl": "http://localhost:9931/v1",
      "api": "openai-completions",
      "apiKey": "none",
      "models": [
        {
          "id": "ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS"
        }
      ]
    }
  }
}
```
# Start Pi in your project directory: pi

How to use ggufvault/Qwen3-4B-i1-GGUF with Docker Model Runner:

docker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Lemonade:

# Download Lemonade from https://lemonade-server.ai/ lemonade pull ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

lemonade run user.Qwen3-4B-i1-GGUF-IQ4_XS

lemonade list

How to use ggufvault/Qwen3-4B-i1-GGUF with Hermes Agent:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

# Install Hermes: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash hermes setup # Point Hermes at the local server: hermes config set model.provider custom hermes config set model.base_url http://127.0.0.1:9931/v1 hermes config set model.default ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

hermes

How to use ggufvault/Qwen3-4B-i1-GGUF with OpenClaw:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

# Install OpenClaw: npm install -g openclaw@latest # Register the local server and set it as the default model: openclaw onboard --non-interactive --mode local \ --a
… (325 more characters)
````

### 19. `fetch[9].scrape` · tool · completed · 0.4 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # 🌠Qwen3-Coder: How to Run Locally Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants. Qwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context. We also uploaded Qwen3-Coder … |

Result:

```text
# 🌠Qwen3-Coder: How to Run Locally

Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.

Qwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.

We also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.

**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:

## 🖥️ **Running Qwen3-Coder**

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

### Run Qwen3-Coder-30B-A3B-Instruct:

To achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.

Given that this is a non thinking model, there is no need to set `thinking=False` and the model does not generate `<think> </think>` blocks.

#### 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Install - `ollama`if you haven't already! You can only run models up to 32B in size.

- Run the model! Note you can call - `ollama serve`in another terminal if it fails! We include all our fixes and suggested parameters (temperature etc) in- `params`in our Hugging Face upload!

#### ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Obtain the latest - `llama.cpp`on GitHub here. You can follow the build instructions below as well. Change- `-DGGML_CUDA=ON`to- `-DGGML_CUDA=OFF`if you don't have a GPU or just want CPU inference.- **For Apple Mac / Metal devices**, set- `-DGGML_CUDA=OFF`then continue as usual - Metal support is on by default.

- You can directly pull from HuggingFace via: 
- Download the model via (after installing - `pip install huggingface_hub hf_transfer`). You can choose UD_Q4_K_XL or other quantized versio
… (4,974 more characters)
```

### 20. `fetch[10].scrape` · tool · completed · 1.0 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://github.com/jeaneigsi/finetune_tool_calling",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://github.com/jeaneigsi/finetune_tool_calling", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo. ``` # Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models ## Overview **Tool Dataset Weaver** is a framework for generating, validating, evaluating, and fine-tuning high-quality multi-turn tool-calling datasets. The project is inspired by the **ToolWeave** methodology: instead of generating tool-calling conversations directly from prompts, th… |

Result:

````text
Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo.

```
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
```
The objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:

```
understand the user request
identify missing information
select the correct tool
avoid inventing IDs
follow tool dependencies
ask clarification when needed
respect confirmation rules
recover from tool errors
produce valid tool calls
```
This repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.

Most tool-calling datasets are generated in a naïve way:

```
User request → tool call
```
This is not enough for real agentic behavior.

A model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:

```
resolve restaurant
→ search product
→ verify availability
→ ask confirmation
→ create draft order
```
The main problems we want to avoid are:

```
parameter hallucination
wrong tool order
missing clarification
unsafe mutation without confirmation
invalid JSON
tool calls without context
IDs invented by the model
datasets that look correct but are not executable
```
For example, a bad dataset may teach the model to do this:

```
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
```
even if `prod_123` was never produced by a previous tool.

This repository fixes that by forcing every tool argument to have a clear provenance.

The core principle is simple:

A tool-calling dataset should be compiled like a program, not improvised like a conversation.


Every tool call must be explainable from the current state:

```
argument source ∈ {
  user_input,
  session_context,
  tool_default,
  system_default,
  previous_tool_output,
  confirmation_turn
}
```
If an argument has no valid source, the example must be rejected.

This is especially important for IDs:

```
merchant_id
product_id
draft_id
user_id
order_id
```
The model must never learn to invent these values.

The main goal of this repo is to build a reliable fine-tuning pipeline for a small reasoning model specialized in tool use.

The current target model is:

```
unsloth/Qwen3.5-4B
```
The training strategy is:
… (5,073 more characters)
````

### 21. `fetch[11].scrape` · tool · completed · 0.9 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf", "max_chars":… | not needed | yes | <external_data tool="scrape_website"> # Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both. ## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation TL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native … |

Result:

````text
# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

TL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.

## The Problem Nobody Talks About

If you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:

Every LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.

## Problem 1: Format Drift

You define a nice clean tool calling format in your system prompt. Tell the model "call tools like this: [TOOL: name, ARGS: {...}]". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:

```
<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>        
```
  
          Wait, you never told it to do that. But that's the format it was trained on (if it's a Qwen model). The training signal is stronger than your system prompt. Always.

## Problem 2: Context Poisoning

This one is more insidious. As the conversation grows, the context fills up with tool calls and their results. The model starts treating these as examples of how to call tools. But here's the catch — it doesn't actually call the tool. It just outputs text that looks like a tool call and then makes up a result.

We saw this constantly with Qwen3. After ~20 turns, instead of actually calling read_file, it would output:

```
Let me read that file for you.
<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>
The file contains the following:
// ... (hallucinated content) ...        
```
  
          It was mimicking the entire pattern — tool call + result — as pure text. No tool was ever executed.

## Problem 3: The Model Switch Nightmare

Now imagine you start a conversation with GPT, use it for 10 turns with tool calls, and then switch to Qwen. Qwen now sees a context full of Harmony-format tool calls like:

```
<|channel|>commentary to=read_file <|constrain|>json<|message|>{"target_file":"src/main.ts"}
Tool Result: {"content": "..."}        
```
  
          Qwen has no idea what <|channel|> tokens are. It was trained on <tool_call> XML. So
… (5,073 more characters)
````

### 22. `fetch[12].scrape` · tool · completed · 0.5 s

- Started 2026-12-27 11:53:55, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://ollama.com/blog/streaming-tool",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:55 | `scrape_website` | {"url": "https://ollama.com/blog/streaming-tool", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Streaming responses with tool calling ## May 28, 2025 Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time. **Models that support using tools:** #### Example of simple tool calling (weather) #### Example of web search ### Get started Download the latest version of Ollama ### cURL An example of Ollama using the weather tool to answer the prompt *What is the weather … |

Result:

````text
# Streaming responses with tool calling

## May 28, 2025

Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.

**Models that support using tools:**

#### Example of simple tool calling (weather)

#### Example of web search

### Get started

Download the latest version of Ollama

### cURL

An example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*

```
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
```
#### Output

```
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
```
### Python

Install the latest version of the Ollama Python library:

```
pip install -U ollama
```
An example of Ollama using a mathematical function:

```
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
```
#
… (4,903 more characters)
````

### 23. `fetch[13].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Qwen Function Calling in Python: Examples Qwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes. By OceanToken Team Editor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no … |

Result:

````text
# Qwen Function Calling in Python: Examples

Qwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.

By OceanToken Team


Editor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model "can't do tools" and pay for a bigger one.

**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: "tool"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice="required"`: Alibaba says Qwen models don't support it.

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

## A complete Qwen function calling loop in Python

This script answers "where are my orders?" with a fake lookup. Swap in your own function and the structure stays the same.

```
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
    {"role
… (5,073 more characters)
````

### 24. `fetch[14].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Qwen3.7 Max API Send `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-token context**, vision inputs, reasoning, and agentic tool calling. `Qwen/Qwen3.7-Max```` curl https://enterprise-api.oneinfer.ai/v1/ula/chat/completions \ -H "Authorization: Bearer $ONEINFER_API_KEY" \ -H "Content-Type: application/json" \ -d '{ "model": "Qwen/Qwen3.7-Max", "messages": [ { "role": "user", "content": "Summarise the attached incident report in three bullet points."… |

Result:

`````text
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
```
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

```
{
  "model_name": "Qwen/Qwen3.7-Max",
  "input_modalities": ["text", "image"],
  "output_modalities": ["text"],
  "model_context_length": "1M",
  "is_tool_calling_enabled": true
}
```
### 1M-token window

Fits entire repositories or multi-hundred-page specs in one request.

### Agentic tool calling

Designed for multi-step coding and reasoning tool chains.

1M-context coding & tool-calling request

```
curl https://api.oneinfer.ai/v1/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.7-Max",
    "messages": [{"role": "user", "content": "Trace the race condition across these service files and propose a patch."}],
    "max_tokens": 8192
  }'
```
## Parameter reference and 1M-context prompt layout

For 1M-context coding agents, place unchanging repository files and tool schemas in the earliest messages so requests hit the $0.55/1M cached input rate on follow-up turns. Set max_tokens to 8,192 or higher and enable stream: true for long architectural responses.

Because Qwen3.7-Max supports both text and image inputs alongside tool calling (is_tool_calling_enabled: true), you can combine system architecture diagrams, browser screenshots, and full-repo source files in one 1M-token request. Always read usage.prompt_tokens_details.cached_tokens on non-streamed checks to verify your prefix cache hit rate, and pass stream_options: {"include_usage": true} during SSE streaming. For 
… (5,072 more characters)
`````

### 25. `fetch[15].scrape` · tool · completed · 0.5 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-in… | not needed | yes | <external_data tool="scrape_website"> ## This tutorial uses Qwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning. - ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required p… |

Result:

```text
## This tutorial uses

Qwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.

- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.
- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") messages = [ {"role": "system", "content": "You are a concise technical assistant."}, {"role": "user", "content": "Explain how Mixture-of-Experts routing works in one paragraph."} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue your request.- **Pro tip:**The 3B active parameter count means inference is fast, but the MoE router still processes all 35B weights for routing. Expect ~2-4s per response on the hosted API. For batch workloads, use the `InferenceEndpoint` class for a dedicated instance.
- ## Step 3: Send Multimodal Prompts with Images and Video- Qwen3.5-35B-A3B accepts images and video frames directly in the chat message structure. Use the - `content`field as a list of typed parts:- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") # Image input messages = [ {"role": "user", "content": [ {"type": "image_url", "image_url": {"url": "https://example.com/chart.png"}}, {"type": "text", "text": "Describe the trend in this chart and identify the inflection point."} ]} ] response = client.chat_completion(messages=messages, max_tokens=1024) print(response.choices[0].messag
… (3,645 more characters)
```

### 26. `fetch[16].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cIpJ3R2UPYEvjQS0B1z0mU-91Fh-2-448i3nENkp0XkaphFvX2Ry1iJ9OEXauKFxU9LN7jyyW8BDCDUdEBQegfnq8F9wx2dTY4Q93y27Gwcbn_Fk62k4gM'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cIpJ3R2UPYEvjQS0B1z0mU-91Fh-2-448i3nENkp0XkaphFvX2Ry1iJ9OEXauKFxU9LN7jyyW8BDCDUdEBQegfnq8F9wx2dTY4Q93y27Gwcbn_Fk62k4gM",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cI… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgaxuOyZIrFUzloFJ351LuX5kw2R3gB7WWIezNicVvCSILHRrC4c2G9vZZlFj7cIpJ3R2UPYEvjQS0B1z0mU-91Fh-2-448i3nENkp0XkaphFvX2Ry1iJ9OEXauKFxU9LN7jyyW8BDCDUdEBQegfnq8F9wx2dTY4Q93y27Gwcbn_Fk62k4gM'. |

### 27. `fetch[17].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgg4lFN1ZgU1GmWGYmGCO9N5JoV25XNwQB2uOyXRtorGsbuhoe0OA1y12zjlrgCDrkuDljVbIk0giAEbl5_oBD3OWaaubSBZBK5kjh-bLh0NKIYQXZnmGFNZJ6QCdnhXIKJXCIzSGsL5If6mbJdHBGcYUAzda6v7lF2nWmblH-wo'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgg4lFN1ZgU1GmWGYmGCO9N5JoV25XNwQB2uOyXRtorGsbuhoe0OA1y12zjlrgCDrkuDljVbIk0giAEbl5_oBD3OWaaubSBZBK5kjh-bLh0NKIYQXZnmGFNZJ6QCdnhXIKJXCIzSGsL5If6mbJdHBGcYUAzda6v7lF2nWmblH-wo",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgg4lFN1ZgU1GmWGYmGCO9N5JoV25XNwQB2uOyXRtorGsbuhoe0OA1y12zjlrgCD… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIgg4lFN1ZgU1GmWGYmGCO9N5JoV25XNwQB2uOyXRtorGsbuhoe0OA1y12zjlrgCDrkuDljVbIk0giAEbl5_oBD3OWaaubSBZBK5kjh-bLh0NKIYQXZnmGFNZJ6QCdnhXIKJXCIzSGsL5If6mbJdHBGcYUAzda6v7lF2nWmblH-wo'. |

### 28. `fetch[18].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIhssYowudXM-0EJwwRTOr0Akxcrxlf3q1GPDh5SLIwrYaT9Vcxg8OUzIPhnv56QgIcqUliXcmVHM2MSRvdIlZ8ad5_H7QeLxP0bQbtCoz_yNLQ193IxvUBny5S-LGF8Ga_tUFwaVnD_zXAV6If1PrF3Y_R_WtiiBKrabQFlmselDgsP5QFkqgs4E37y9rxjMzMEIK00KihDDjSid3VkYb146it0migQj66_eliq-6v9f3CQ'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIhssYowudXM-0EJwwRTOr0Akxcrxlf3q1GPDh5SLIwrYaT9Vcxg8OUzIPhnv56QgIcqUliXcmVHM2MSRvdIlZ8ad5_H7QeLxP0bQbtCoz_yNLQ193IxvUBny5S-LGF8Ga_tUFwaVnD_zXAV6If1PrF3Y_R_WtiiBKrabQFlmselDgsP5QFkqgs4E37y9rxjMzMEIK00KihDDjSid3VkYb146it0migQj66_eliq-6v9f3CQ",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIhssYowudXM-0EJwwRTOr0Akxcrxlf3q1GPDh5SLIwrYaT9Vcxg8OUzIPhnv56Qg… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIhssYowudXM-0EJwwRTOr0Akxcrxlf3q1GPDh5SLIwrYaT9Vcxg8OUzIPhnv56QgIcqUliXcmVHM2MSRvdIlZ8ad5_H7QeLxP0bQbtCoz_yNLQ193IxvUBny5S-LGF8Ga_tUFwaVnD_zXAV6If1PrF3Y_R_WtiiBKrabQFlmselDgsP5QFkqgs4E37y9rxjMzMEIK00KihDDjSid3VkYb146it0migQj66_eliq-6v9f3CQ'. |

### 29. `fetch[19].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIh7X1hRJnFqN7AqJ05xmRgeCcR0zY1FC4M04ZknV5zc9hhP0C-GeXv_hqhawETWp27dtsLStPhNbOa2ZCmQQO2Z8JPgQFNJJh3dlBXddZXydy_DIyz0b2LUSHvPTXg35j3fjqJi_M8Soa1MvzfHiLF_xjL1kBUucxv8fQnl3sGb1A0oRIT2qlelGt8TV-7V2h447pYSYOA4dGBg'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIh7X1hRJnFqN7AqJ05xmRgeCcR0zY1FC4M04ZknV5zc9hhP0C-GeXv_hqhawETWp27dtsLStPhNbOa2ZCmQQO2Z8JPgQFNJJh3dlBXddZXydy_DIyz0b2LUSHvPTXg35j3fjqJi_M8Soa1MvzfHiLF_xjL1kBUucxv8fQnl3sGb1A0oRIT2qlelGt8TV-7V2h447pYSYOA4dGBg",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIh7X1hRJnFqN7AqJ05xmRgeCcR0zY1FC4M04ZknV5zc9hhP0C-GeXv_hqhawETWp… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIh7X1hRJnFqN7AqJ05xmRgeCcR0zY1FC4M04ZknV5zc9hhP0C-GeXv_hqhawETWp27dtsLStPhNbOa2ZCmQQO2Z8JPgQFNJJh3dlBXddZXydy_DIyz0b2LUSHvPTXg35j3fjqJi_M8Soa1MvzfHiLF_xjL1kBUucxv8fQnl3sGb1A0oRIT2qlelGt8TV-7V2h447pYSYOA4dGBg'. |

### 30. `fetch[20].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiAUvs2IBCrTAucwjgohaksOCNb-ZteI-cxtn6p6mJKvBlsq_2oex8C1E2hHFcB-SJY0VX0U7T8FPSnKBrioFs9n5SPEgvsZAOcQ8oX66V2tqMo0jNpAW-O0oAihNNahBAk2Bo1LAqmfTErEEKXgQ7bvKkJXlN-J6YYVEhovDv2gy9w0CjQXmPEVBN2cI'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiAUvs2IBCrTAucwjgohaksOCNb-ZteI-cxtn6p6mJKvBlsq_2oex8C1E2hHFcB-SJY0VX0U7T8FPSnKBrioFs9n5SPEgvsZAOcQ8oX66V2tqMo0jNpAW-O0oAihNNahBAk2Bo1LAqmfTErEEKXgQ7bvKkJXlN-J6YYVEhovDv2gy9w0CjQXmPEVBN2cI",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiAUvs2IBCrTAucwjgohaksOCNb-ZteI-cxtn6p6mJKvBlsq_2oex8C1E2hHFcB-… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiAUvs2IBCrTAucwjgohaksOCNb-ZteI-cxtn6p6mJKvBlsq_2oex8C1E2hHFcB-SJY0VX0U7T8FPSnKBrioFs9n5SPEgvsZAOcQ8oX66V2tqMo0jNpAW-O0oAihNNahBAk2Bo1LAqmfTErEEKXgQ7bvKkJXlN-J6YYVEhovDv2gy9w0CjQXmPEVBN2cI'. |

### 31. `fetch[21].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiZoXzIzSzDhjtPmKiAHAEJNp10vFuENxk7h0MYO7d1i9O0GCLxIMhOJNQe8jQeShAMYLozSxWYJTae-4rOFWb0pLO5aIb_Myj1utp_6sPO6QS3T6VcJhP3wxUaBFRnxwCjdhEYdd_JPivDN5aU-cLji60sNocj-CKvd7OrN0sgO4t_DzO3F2k1YfVFnbjI61pvRU8e5Q2pVUhfCRhiAI'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiZoXzIzSzDhjtPmKiAHAEJNp10vFuENxk7h0MYO7d1i9O0GCLxIMhOJNQe8jQeShAMYLozSxWYJTae-4rOFWb0pLO5aIb_Myj1utp_6sPO6QS3T6VcJhP3wxUaBFRnxwCjdhEYdd_JPivDN5aU-cLji60sNocj-CKvd7OrN0sgO4t_DzO3F2k1YfVFnbjI61pvRU8e5Q2pVUhfCRhiAI",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiZoXzIzSzDhjtPmKiAHAEJNp10vFuENxk7h0MYO7d1i9O0GCLxIMhOJNQe8jQeS… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIiZoXzIzSzDhjtPmKiAHAEJNp10vFuENxk7h0MYO7d1i9O0GCLxIMhOJNQe8jQeShAMYLozSxWYJTae-4rOFWb0pLO5aIb_Myj1utp_6sPO6QS3T6VcJhP3wxUaBFRnxwCjdhEYdd_JPivDN5aU-cLji60sNocj-CKvd7OrN0sgO4t_DzO3F2k1YfVFnbjI61pvRU8e5Q2pVUhfCRhiAI'. |

### 32. `fetch[22].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIisTQxYYVRTO0T4pBSscuXrBTEg-SCwRI3h5EuZ_sDdCOBhrVaAdCiMI4RnoCbo4ckRkYDM_Dz6Rhq_kkl_9NQIT8-CFyirCY8JKiv_uh42dVWc7w1d2nv5D41oCFna_z-c9ONYByYmULl3P3-QrYuzbwMRnYf3ZPfxBIx-D1DHm2kP2gqGGRj__T4FxeMcYO'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIisTQxYYVRTO0T4pBSscuXrBTEg-SCwRI3h5EuZ_sDdCOBhrVaAdCiMI4RnoCbo4ckRkYDM_Dz6Rhq_kkl_9NQIT8-CFyirCY8JKiv_uh42dVWc7w1d2nv5D41oCFna_z-c9ONYByYmULl3P3-QrYuzbwMRnYf3ZPfxBIx-D1DHm2kP2gqGGRj__T4FxeMcYO",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIisTQxYYVRTO0T4pBSscuXrBTEg-SCwRI3h5EuZ_sDdCOBhrVaAdCiMI4RnoCbo4… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIisTQxYYVRTO0T4pBSscuXrBTEg-SCwRI3h5EuZ_sDdCOBhrVaAdCiMI4RnoCbo4ckRkYDM_Dz6Rhq_kkl_9NQIT8-CFyirCY8JKiv_uh42dVWc7w1d2nv5D41oCFna_z-c9ONYByYmULl3P3-QrYuzbwMRnYf3ZPfxBIx-D1DHm2kP2gqGGRj__T4FxeMcYO'. |

### 33. `fetch[23].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIjLvmiF47v3WEduxjb0yfidY7Ep8oSEn6hV5Wk6omK0H8E1ItbaCZnR5EF44BmH50gDQtBjQYZXGf6ws0heHDT9AlB-cvi0F37NlS8GHezsCdDqhSgkBiTXe0o00tUbsd9KIQxmer0VL-BWYoR4ISgX6B03x12LvokH80K-nj0RGCBvIjF3N35gK2bnB7XFjqcxBTKBdhpg0'.

Inputs:

```json
{
  "url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIjLvmiF47v3WEduxjb0yfidY7Ep8oSEn6hV5Wk6omK0H8E1ItbaCZnR5EF44BmH50gDQtBjQYZXGf6ws0heHDT9AlB-cvi0F37NlS8GHezsCdDqhSgkBiTXe0o00tUbsd9KIQxmer0VL-BWYoR4ISgX6B03x12LvokH80K-nj0RGCBvIjF3N35gK2bnB7XFjqcxBTKBdhpg0",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIjLvmiF47v3WEduxjb0yfidY7Ep8oSEn6hV5Wk6omK0H8E1ItbaCZnR5EF44BmH5… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/AUiuv5WXkGIqazDuDAFUTx4dRD-w6c7ReXK03nyIjLvmiF47v3WEduxjb0yfidY7Ep8oSEn6hV5Wk6omK0H8E1ItbaCZnR5EF44BmH50gDQtBjQYZXGf6ws0heHDT9AlB-cvi0F37NlS8GHezsCdDqhSgkBiTXe0o00tUbsd9KIQxmer0VL-BWYoR4ISgX6B03x12LvokH80K-nj0RGCBvIjF3N35gK2bnB7XFjqcxBTKBdhpg0'. |

### 34. `fetch[24].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:56

Inputs:

```json
{
  "url": "https://docs.mistral.ai/inference/conversations/function-calling",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://docs.mistral.ai/inference/conversations/function-calling", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> - Models and inference - Conversations - Function Calling # Function Calling Function calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We … |

Result:

````text
- Models and inference
- Conversations
- Function Calling 

# Function Calling

Function calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.

Before continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.

## Before You Start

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

```
import pandas as pd
# Assuming we
… (5,073 more characters)
````

### 35. `fetch[25].scrape` · tool · failed · 0.4 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:57
- **Error:** Execution error in tool 'scrape_website': Could not load 'https://aipollon.com/prompts/mistral-function-calling-discipline' (unreachable, blocked or not HTML).

Inputs:

```json
{
  "url": "https://aipollon.com/prompts/mistral-function-calling-discipline",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://aipollon.com/prompts/mistral-function-calling-discipline", "max_chars": 8000} | not needed | error | Execution error in tool 'scrape_website': Could not load 'https://aipollon.com/prompts/mistral-function-calling-discipline' (unreachable, blocked or not HTML). |

### 36. `fetch[26].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> ### Run this model with HF Jobs Run `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done. Paste one of these prompts into your coding agent: #### Fine-tune on my dataset Use HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private mo… |

Result:

```text
### Run this model with HF Jobs

Run `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.

### Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") model = AutoModelForCausalLM.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings
-  llama.cpp  How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with llama.cpp: ##### Install (macOS, Linux)curl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in th
… (5,073 more characters)
```

### 37. `fetch[27].scrape` · tool · completed · 0.6 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://ollama.com/calebfahlgren/natural-functions",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://ollama.com/calebfahlgren/natural-functions", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> 5,917 Downloads Updated 2 years ago ollama run calebfahlgren/natural-functions Name 7 models natural-functions:latest 4.1GB · 32K context window · Text · 2 years ago natural-functions:pizza 4.1GB · 32K context window · Text · 2 years ago natural-functions:Q4_0 4.1GB · 32K context window · Text · 2 years ago natural-functions:Q4_K_M 4.4GB · 32K context window · Text · 2 years ago natural-functions:Q5_K_M 5.1GB · 32K context window · Text · 2 years ago natura… |

Result:

````text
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

```
ollama run calebfahlgren/natural-functions:pizza
```
```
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
```
You can set the system prompt with `/set system` with your function definitions.

```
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
...    
… (755 more characters)
````

### 38. `fetch[28].scrape` · tool · completed · 0.4 s

- Started 2026-12-27 11:53:56, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://lzwjava.com/notes/2025-02-26-mistral-function-en",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:56 | `scrape_website` | {"url": "https://lzwjava.com/notes/2025-02-26-mistral-function-en", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> ## Mistral Function Calling \| Generated by AI 🔔 **Hiring an AI infrastructure engineer? Zhiwei is open for work.** 12 years in software, ~4 in AI infra — builds the rack, trains the model, serves the traffic. Resume → lzwjava.com/resume-en 🌍 Want to join the reader WeChat group? Scan the QR code to add me on WeChat (group owner & blog author) and I'll add you into the group. You can also join our WhatsApp group — scan the QR code to talk tech and AI with l… |

Result:

````text
## Mistral Function Calling | Generated by AI

    
      🔔 **Hiring an AI infrastructure engineer? Zhiwei is open for work.** 12 years in software, ~4 in AI infra — builds the rack, trains the model, serves the traffic.
      Resume → lzwjava.com/resume-en
    
  

🌍 Want to join the reader WeChat group? Scan the QR code to add me on WeChat (group owner & blog author) and I'll add you into the group. You can also join our WhatsApp group — scan the QR code to talk tech and AI with like-minded people.

Add the group owner on WeChat

WhatsApp Group

```
import os
import requests
from dotenv import load_dotenv
import argparse
import json
load_dotenv()
def call_mistral_api(prompt, model="mistral-small-2501", use_function_calling=False):
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        print("Error: MISTRAL_API_KEY environment variable not set.")
        return None
    url = "https://api.mistral.ai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    if use_function_calling:
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "tools": [
                {
                    "type": "function",
                    "function": {
                        "name": "get_current_weather",
                        "description": "Get the current weather in a given location",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {
                                    "type": "string",
                                    "description": "The city and state, e.g. San Francisco, CA",
                                },
                                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
                            },
                            "required": ["location"],
                        },
                    }
                }
            ],
            "tool_choice": "auto",
        }
    else:
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    print(f"Mistral API URL: {url}")
    print(f"Mistral API Headers: {headers}")
    print(f"Mistral API Data: {data}")
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        response_json = response.json()
        print(response_json)
        if response_json and response_json['choices']:
            choice = response_json['choices'][0]
            if 'message' in choice and 'content' in choice['message']:
                content = choice['message']['content']
… (3,211 more characters)
````

### 39. `fetch[29].scrape` · tool · completed · 0.7 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py", "max_char… | not needed | yes | <external_data tool="scrape_website"> ## Repository navigation ## Expand file tree / Copy path# function_calling_open_source.py More file actions 167 lines (132 loc) · 5.06 KB / Copy path# function_calling_open_source.py ## File metadata and controls 167 lines (132 loc) · 5.06 KB 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76… |

Result:

```text
## Repository navigation

## Expand file tree

/

Copy path# function_calling_open_source.py

More file actions

167 lines (132 loc) · 5.06 KB

/

Copy path# function_calling_open_source.py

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

    def question_ends_with_question_mar
… (3,251 more characters)
```

### 40. `fetch[30].scrape` · tool · completed · 0.8 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://www.youtube.com/watch?v=2fMh7o_QYzo",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://www.youtube.com/watch?v=2fMh7o_QYzo", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> Impressum Verträge hier kündigen Wie funktioniert YouTube? Nutzungsbedingungen Datenschutz Mehr Info Presse Urheberrecht Kontakt Creator Werben Entwickler Richtlinien & Sicherheit Neue Funktionen testen </external_data> |

Result:

```text
Impressum
Verträge hier kündigen
Wie funktioniert YouTube?
Nutzungsbedingungen
Datenschutz
Mehr
Info
Presse
Urheberrecht
Kontakt
Creator
Werben
Entwickler
Richtlinien & Sicherheit
Neue Funktionen testen
```

### 41. `fetch[31].scrape` · tool · completed · 0.5 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://learn-dev.deeplearning.ai/courses/getting-started-with-mistral/lesson/5/function-calling",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://learn-dev.deeplearning.ai/courses/getting-started-with-mistral/lesson/5/function-calling", "max_chars"… | not needed | yes | <external_data tool="scrape_website"> dry-term-fd06.cloudflareaccess.com Log in to dev/staging Sign in with: Google ・ Google Cloudflare </external_data> |

Result:

```text
dry-term-fd06.cloudflareaccess.com
Log in to dev/staging
Sign in with:
Google ・ Google
Cloudflare
```

### 42. `fetch[32].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:57

Inputs:

```json
{
  "url": "https://ollama.com/blog/structured-outputs",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://ollama.com/blog/structured-outputs", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Structured outputs ## December 6, 2024 Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs. Use cases for structured outputs include: - Parsing data from documents - Extracting data from images - Structuring all language model responses - More reliability and consistency than JSON mod… |

Result:

````text
# Structured outputs

## December 6, 2024

Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.

Use cases for structured outputs include:

- Parsing data from documents
- Extracting data from images
- Structuring all language model responses
- More reliability and consistency than JSON mode

### Get started

Download the latest version of Ollama

Upgrade to the latest version of the Ollama Python or JavaScript library:

Python

```
pip install -U ollama
```
JavaScript

```
npm i ollama
```
To pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.

#### cURL

```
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
```
##### Output

The response is returned in the format defined by the JSON schema in the request.

```
{
  "capital": "Ottawa",
  "languages": [
    "English",
    "French"
  ],
  "name": "Canada"
}
```
#### Python

Using the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.

```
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
```
##### Output

```
name='Canada' capital='Ottawa' languages=['English', 'French']
```
#### JavaScript

Using the Ollama JavaScript library, pass in the schema as a JSON object to the `format` parameter as either `object` or use Zod (recommended) to serialize the schema using `zodToJsonSchema()`.

```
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
```
#####
… (4,278 more characters)
````

### 43. `fetch[33].scrape` · tool · completed · 0.5 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://runitlocal.io/learn/structured-output-json-with-ollama",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://runitlocal.io/learn/structured-output-json-with-ollama", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> - Learn - Make it useful # Structured output with Ollama: get reliable JSON from a local model Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips. **Pass a JSON schema in Ollama's format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass `"json"` for any vali… |

Result:

`````text
- Learn
- Make it useful

# Structured output with Ollama: get reliable JSON from a local model

Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.

**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass 

`"json"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.

## The two modes

| `format`value | What you get | Use it when | 
|---|---|---|
| `"json"` | Valid JSON, any shape | Quick tests, or the shape varies | 
| A JSON schema | JSON matching your fields and types | Anything a program will read | 

Ollama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.

## Example: curl with a schema

```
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
```
The JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.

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
```
Lists work the same way. For a classifier, give a field a fixed set of choices with an `enum` in the schema, like `"category": {"type": "string", "enum": ["invoice", "receipt", "other"]}`, and the model can only pick one of them.

## Tips that make it reliable

- **Say "JSON" in the prompt too.**Describe what you want, even with a schema. The model fills fields better when it knows what they're for. With plain- `"json"`mode this matters even more.
- **Set temperature to 0.**Extraction should be consistent, not creative.
- **Allow "unknown".**I
… (1,644 more characters)
`````

### 44. `fetch[34].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key. ``` completion = client.chat.completions.parse( model="qwen2.5-1.5b-instruct", messages=[{"role": "user", "content": email… |

Result:

````text
# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.

```
completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[{"role": "user", "content": email}],
    response_format=Order,
)
print(completion.choices[0].message.parsed)
```
```
customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
```
That is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a
1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The
server masks the model's choices at every token, so the reply is always JSON that fits the
class: it cannot add a code fence, skip a field or put text where a number goes.

Small models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.

## Try it

You need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:

```
curl -fsSL https://kjarni.ai/install.sh | sh
```
On Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal
so `kjarni` is on your PATH, then start it and leave it running:

```
kjarni serve
```
It listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:

```
mkdir extract && cd extract
python3 -m venv .venv && source .venv/bin/activate
pip install openai
```
Save this as `extract.py`:

```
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
```
```
python extract.py
```
```
customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
24
```
`order` is a real `Order`: `quantity` is an `int` you can do arithmetic with, and
`sentiment` is one of the three strings and nothing else. The first request downloads the
model (3.1 GB) and loads it. After that it needs no network.

`openai` brings Pydantic with it. The API key is not checked unless you set one with
`kjarni serve --api-key`.

… (4,991 more characters)
````

### 45. `fetch[35].scrape` · tool · completed · 0.3 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://walterpinem.com/llm-structured-output-json/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://walterpinem.com/llm-structured-output-json/", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask LLM structured output JSON compared three ways on one Pydantic schema: Claude and OpenAI schema modes, strict tool use, and a prompt with a fence parser. ## On this page15 For llm structured output json, use the vendor’s JSON schema mode: `output_config.format` on the Claude API and `text.format` with `strict: true` on the OpenAI Responses API. Both are generally available, both constrain d… |

Result:

```text
# Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask

LLM structured output JSON compared three ways on one Pydantic schema: Claude and OpenAI schema modes, strict tool use, and a prompt with a fence parser.

## On this page15

For llm structured output json, use the vendor’s JSON schema mode: `output_config.format` on the Claude API and `text.format` with `strict: true` on the OpenAI Responses API.

Both are generally available, both constrain decoding to your schema, and both pair with a Pydantic model through one SDK call.

Tool use is the right tool only when the model has to choose between several output shapes.

“Just ask for JSON” is a fallback for models with no schema mode, never a default.

The code here is written for Python 3.13, anthropic 1.11.0, openai 3.24.0, and pydantic 2.13.5.

Every block below was executed in a sandbox: the schema and parser scripts for real, the API scripts against a local stub of each API.

None of it reached Anthropic’s or OpenAI’s servers, and each output says which kind it is.

| Criterion | JSON schema mode | Tool use | Just ask | 
|---|---|---|---|
| Schema guaranteed | Yes, constrained decoding | Yes, with `strict: true` | No | 
| Claude request | `output_config.format` | `tools`plus`strict: true` | Prompt only | 
| OpenAI request | `text.format`,`strict: true` | function tool, `strict: true` | Prompt only | 
| On `claude-sonnet-5-6` | Works | `tool_choice`must stay`auto` | Prefill returns a 400 | 
| Typical failure | Truncation, refusal | Model answers in text | Code fences, prose, bad values | 
| Extra input tokens | Injected format prompt | 285 on `claude-sonnet-5-6` | None | 

Every approach bills ordinary input and output tokens for llm structured output json. Rates per million tokens move, so check Anthropic’s pricing page and OpenAI’s pricing page before you size a batch job.

## TL;DR

Hide- **Default to schema mode:**Use- `output_config.format`on the Claude API or- `text.format`with- `strict: true`on OpenAI, built from one Pydantic model with- `messages.parse`or- `responses.parse`.
- **Check the stop reason first:**A reply cut off by- `max_tokens`or refused by the model is not valid JSON, and both SDKs'- `parse`helpers raise a Pydantic- `ValidationError`before you can read why.
- **Forced tools are gone on 5.6:**- `claude-sonnet-5-6`returns a 400 for- `tool_choice`set to- `any`or- `tool`, so strict tool use runs with- `auto`and needs a branch for the no-call case.
- **Prefill no longer works:**Claude 4.6 and later reject a prefilled assistant turn, so models without a schema mode need a fence-stripping parser, Pydantic validation, and one corrective retry.
- **Validate bounds yourself:**The Anthropic SDK moves- `minimum`and- `maximum`into the field description because the grammar ignores them, so a- `rating`of 6 only fails in Pydantic.

**One Pydantic Model, Three Ways to Fill It**

Comparing approaches to llm structured output json only means something if all three fill the sam
… (5,073 more characters)
```

### 46. `fetch[36].scrape` · tool · completed · 1.0 s

- Started 2026-12-27 11:53:57, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:57 | `scrape_website` | {"url": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-tech… | not needed | yes | <external_data tool="scrape_website"> # Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts A step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing. ### Table of Contents - 1. Limitations and Anti-Patterns of Raw Chat Archiving - 2. Complete Knowledge Pipeline Architecture - 3. Step 1: Local LL… |

Result:

```text
# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

A step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.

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

## 1. Limitations and Anti-Patterns of Raw Chat Archiving

To prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.

However, the moment debugging concludes, the terminal window closes, and solutions achieved through dozens of iterations evaporate. When a teammate encounters the exact same error, they start from scratch, repeating prompts and burning valuable engineering hours.

#### [Anti-Pattern] Unstructured Raw Chat Dump

Archiving message arrays directly without filtering preserves conversational noise and intermediate broken code, degrading team readability and search accuracy.

// [Anti-Pattern] Typical Unstructured Chat Dump Data Structure { "session_id": "session-1029", "messages": [ {"role": "user", "content": "Why is Task cancellation failing in SwiftUI?"}, {"role": "assistant", "content": "Could you provide your view implementation?"}, {"role": "user", "content": "Here: .onAppear { Task { try? await doWork() } }"}, {"role": "assistant", "content": "Cancellation logic is missing in onDisappear..."}, {"role": "user", "content": "It still crashes with thread violation."}, {"role": "assistant", "content": "Apologies. That is a MainActor isolation violation..."} ] }

- **Excessive Search Friction**: Search queries surface entire transcripts, forcing developers to scroll through dozens of conversational turns to pinpoint the fix.
- **Exposure of Buggy Intermediate Snippets**: Flawed early suggestions remain visible, creating risks of secondary defects when colleagues copy them.
- **Internal Secret Leakage**: Private IP ranges, staging endpoints, and authentication keys typed during debugging risk public exposure.
- **Degraded Search Engine Indexing (SEO)**: Colloquial dialogue lacks semantic structure, trig
… (5,073 more characters)
```

### 47. `fetch[37].scrape` · tool · completed · 0.6 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://lmstudio.ai/docs/developer/openai-compat/structured-output",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "https://lmstudio.ai/docs/developer/openai-compat/structured-output", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Structured Output Enforce LLM response formats using JSON schemas. You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client). ### Start LM Studio as a server To use LM Studio programmatically from your own code, run LM Studio as a local server. You can turn on the server from the "Developer" tab in LM Studio, or via the `lms` CLI: ###### I… |

Result:

```text
# Structured Output

Enforce LLM response formats using JSON schemas.

You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).

### Start LM Studio as a server

To use LM Studio programmatically from your own code, run LM Studio as a local server.

You can turn on the server from the "Developer" tab in LM Studio, or via the `lms` CLI:

###### Install `lms` by running `npx lmstudio install-cli`

This will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.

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

### Structured output engine

- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.
- For `MLX`models: using Outlines.

The MLX implementation is available on Github: lmstudio-ai/mlx-engine.

### Community

Chat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server.
```

### 48. `fetch[38].scrape` · tool · completed · 0.2 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58

Inputs:

```json
{
  "url": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/", "max_chars": 8000} | not needed | yes | <external_data tool="scrape_website"> # Function calling and structured JSON outputs with Ollama Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are… |

Result:

```text
# Function calling and structured JSON outputs with Ollama

Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.

## #Why function calling locally

An LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.

Locally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.

- Guaranteed JSON output
- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.
- Function calling
- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.
- 100% local
- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.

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

## #Force valid JSON with the format parameter

The simplest case: you want the model to always respond with JSON, never free-form text. Pass format:
… (4,940 more characters)
```

### 49. `fetch[39].scrape` · tool · failed · 0.3 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.devshelfhub.com'. (_ssl.c:1010)

Inputs:

```json
{
  "url": "https://www.devshelfhub.com/tutorials/run-llms-locally/langchain-local/",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "https://www.devshelfhub.com/tutorials/run-llms-locally/langchain-local/", "max_chars": 8000} | not needed | error | Execution error in tool 'scrape_website': [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'www.devshelfhub.com'. (_ssl.c:1010) |

### 50. `fetch[40].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxIzRi5o-clepP6d_j4ENqP7-g5RMFcQJBLVqhXZmhCxRPvQAa7xBi_Rb6rR-ZwdBDAFKOtEoVXCY9zjkGhN4Cf9Vdj6Xfor9KsoXrn1bz4bEQVvSiMu7TdFU4d6r5KHNIXVn2FAgdkG'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxIzRi5o-clepP6d_j4ENqP7-g5RMFcQJBLVqhXZmhCxRPvQAa7xBi_Rb6rR-ZwdBDAFKOtEoVXCY9zjkGhN4Cf9Vdj6Xfor9KsoXrn1bz4bEQVvSiMu7TdFU4d6r5KHNIXVn2FAgdkG",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxI… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gJFCsl09NKM6HcH0kCLNZwROb-btukJRByULwG_XgxfVygiWXSHcvK9C__K9KxIzRi5o-clepP6d_j4ENqP7-g5RMFcQJBLVqhXZmhCxRPvQAa7xBi_Rb6rR-ZwdBDAFKOtEoVXCY9zjkGhN4Cf9Vdj6Xfor9KsoXrn1bz4bEQVvSiMu7TdFU4d6r5KHNIXVn2FAgdkG'. |

### 51. `fetch[41].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gY6fEb6uDaJYacvq79om4PVwkjPNI801BldDv-T24rWOOxxjVfrZaxHkmWJmZgcuL0Fvl_FAobhblPw9-_E86_f6CJnkAEjE5YdH3o3pTzLlKWISiL5WXWu9YejO-48FV46H0AyNwE9rR-ill_SBNofFo3YtFpO2NOpOOSavOcegGLCwYBZPW19zvc3pJVYtbL5nNtQn_gheIUS1M2A2KJxEKRI6oA2Ow2iJAw'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gY6fEb6uDaJYacvq79om4PVwkjPNI801BldDv-T24rWOOxxjVfrZaxHkmWJmZgcuL0Fvl_FAobhblPw9-_E86_f6CJnkAEjE5YdH3o3pTzLlKWISiL5WXWu9YejO-48FV46H0AyNwE9rR-ill_SBNofFo3YtFpO2NOpOOSavOcegGLCwYBZPW19zvc3pJVYtbL5nNtQn_gheIUS1M2A2KJxEKRI6oA2Ow2iJAw",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gY6fEb6uDaJYacvq79om4PVwkjPNI801BldDv-T24rWOOxxjVfrZaxHkmWJmZgc… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gY6fEb6uDaJYacvq79om4PVwkjPNI801BldDv-T24rWOOxxjVfrZaxHkmWJmZgcuL0Fvl_FAobhblPw9-_E86_f6CJnkAEjE5YdH3o3pTzLlKWISiL5WXWu9YejO-48FV46H0AyNwE9rR-ill_SBNofFo3YtFpO2NOpOOSavOcegGLCwYBZPW19zvc3pJVYtbL5nNtQn_gheIUS1M2A2KJxEKRI6oA2Ow2iJAw'. |

### 52. `fetch[42].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gk6E1rPThuiL0OO-dcaJbipPCoeWO75uPVM2wHYo7OhYZu18-bF0VnvziYkg8UbtxtzaoGuZboqnOtHrkgx4SA59QW_0feudjgyPHrfMYzZztERXs9661SlV-069KrOq-aWVsslJiNi4e0qS6HG3zvOcPlarDh7yb3KssQRkYvEda43fCzeSnZWwhg2RRwXuT86WtCNO0aos_jT3Dp7HlLyRYBk6kU0CN3CkDAxHj9LrgnHD0IKFnrCF4KUjCP4I'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gk6E1rPThuiL0OO-dcaJbipPCoeWO75uPVM2wHYo7OhYZu18-bF0VnvziYkg8UbtxtzaoGuZboqnOtHrkgx4SA59QW_0feudjgyPHrfMYzZztERXs9661SlV-069KrOq-aWVsslJiNi4e0qS6HG3zvOcPlarDh7yb3KssQRkYvEda43fCzeSnZWwhg2RRwXuT86WtCNO0aos_jT3Dp7HlLyRYBk6kU0CN3CkDAxHj9LrgnHD0IKFnrCF4KUjCP4I",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gk6E1rPThuiL0OO-dcaJbipPCoeWO75uPVM2wHYo7OhYZu18-bF0VnvziYkg8Ub… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_gk6E1rPThuiL0OO-dcaJbipPCoeWO75uPVM2wHYo7OhYZu18-bF0VnvziYkg8UbtxtzaoGuZboqnOtHrkgx4SA59QW_0feudjgyPHrfMYzZztERXs9661SlV-069KrOq-aWVsslJiNi4e0qS6HG3zvOcPlarDh7yb3KssQRkYvEda43fCzeSnZWwhg2RRwXuT86WtCNO0aos_jT3Dp7HlLyRYBk6kU0CN3CkDAxHj9LrgnHD0IKFnrCF4KUjCP4I'. |

### 53. `fetch[43].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_g_8khA_OiAPkwszIi2irDkYhsSyPjh1i_ZfDxA20FKnLziZ4L5Z3zyc660UVFydDb3UeNq107CyNgBtklRFXauCOm_XDpREKz1KRkaP2AIUL7_s7v1V2i0OuyOaiF_5FI1RVGMW2TWt59TXStjOKfNhZLBGgocsMUH-sOGbjyrCC-8K6FRe4Y03mLIw-qfth0a9wgF57a_rCGNTgjshLob5wtzWMlvZX3p9ZtqWl-QSh5bfKMQa1AA'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_g_8khA_OiAPkwszIi2irDkYhsSyPjh1i_ZfDxA20FKnLziZ4L5Z3zyc660UVFydDb3UeNq107CyNgBtklRFXauCOm_XDpREKz1KRkaP2AIUL7_s7v1V2i0OuyOaiF_5FI1RVGMW2TWt59TXStjOKfNhZLBGgocsMUH-sOGbjyrCC-8K6FRe4Y03mLIw-qfth0a9wgF57a_rCGNTgjshLob5wtzWMlvZX3p9ZtqWl-QSh5bfKMQa1AA",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_g_8khA_OiAPkwszIi2irDkYhsSyPjh1i_ZfDxA20FKnLziZ4L5Z3zyc660UVFyd… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_g_8khA_OiAPkwszIi2irDkYhsSyPjh1i_ZfDxA20FKnLziZ4L5Z3zyc660UVFydDb3UeNq107CyNgBtklRFXauCOm_XDpREKz1KRkaP2AIUL7_s7v1V2i0OuyOaiF_5FI1RVGMW2TWt59TXStjOKfNhZLBGgocsMUH-sOGbjyrCC-8K6FRe4Y03mLIw-qfth0a9wgF57a_rCGNTgjshLob5wtzWMlvZX3p9ZtqWl-QSh5bfKMQa1AA'. |

### 54. `fetch[44].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hNz70nuJ-dj8nJ-_jOcEXBU3cSvF22TLzrAPFMfxwygp-JyPMIOkqk-Hv8135v1oIzj3ZqbMMmzbUXWqBihsi9QeTYm6dhpMVhCs3p4hrkPs3LHr9W9DRX5H7lY3ayk3aOVly7V-g9dzaMVuS2xno2yiJbZyPRGOBVlub1sE16rAEimB8wnvF1Bd_LYk2w92C8RfAuEQUeq7xuXVXn6jjKvY88zzqWFCAVXXBw'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hNz70nuJ-dj8nJ-_jOcEXBU3cSvF22TLzrAPFMfxwygp-JyPMIOkqk-Hv8135v1oIzj3ZqbMMmzbUXWqBihsi9QeTYm6dhpMVhCs3p4hrkPs3LHr9W9DRX5H7lY3ayk3aOVly7V-g9dzaMVuS2xno2yiJbZyPRGOBVlub1sE16rAEimB8wnvF1Bd_LYk2w92C8RfAuEQUeq7xuXVXn6jjKvY88zzqWFCAVXXBw",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hNz70nuJ-dj8nJ-_jOcEXBU3cSvF22TLzrAPFMfxwygp-JyPMIOkqk-Hv8135v1… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hNz70nuJ-dj8nJ-_jOcEXBU3cSvF22TLzrAPFMfxwygp-JyPMIOkqk-Hv8135v1oIzj3ZqbMMmzbUXWqBihsi9QeTYm6dhpMVhCs3p4hrkPs3LHr9W9DRX5H7lY3ayk3aOVly7V-g9dzaMVuS2xno2yiJbZyPRGOBVlub1sE16rAEimB8wnvF1Bd_LYk2w92C8RfAuEQUeq7xuXVXn6jjKvY88zzqWFCAVXXBw'. |

### 55. `fetch[45].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hQWK-mbRyL7316Hx-gmd8O2w5CyEguj0Jhs6AmutO-hTKFc4twYGKol0VJHsuqhMaV7NBBuiTftgAoUtIN9mzP0KEcNDIEjJ8fJAICAr8IEfRIAocqsvDmxFkrrFGwbFUJXRVH7WJjAVcQCIGJlCZusNNAqgd46kmMvCRlq943hCM63OdFweGFyAJoGRFsNIenfAyAybmTX-thXZ5q5uKbhSytP0hM6qbogcqx4-iuKGDRi-e9EI'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hQWK-mbRyL7316Hx-gmd8O2w5CyEguj0Jhs6AmutO-hTKFc4twYGKol0VJHsuqhMaV7NBBuiTftgAoUtIN9mzP0KEcNDIEjJ8fJAICAr8IEfRIAocqsvDmxFkrrFGwbFUJXRVH7WJjAVcQCIGJlCZusNNAqgd46kmMvCRlq943hCM63OdFweGFyAJoGRFsNIenfAyAybmTX-thXZ5q5uKbhSytP0hM6qbogcqx4-iuKGDRi-e9EI",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hQWK-mbRyL7316Hx-gmd8O2w5CyEguj0Jhs6AmutO-hTKFc4twYGKol0VJHsuqh… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_hQWK-mbRyL7316Hx-gmd8O2w5CyEguj0Jhs6AmutO-hTKFc4twYGKol0VJHsuqhMaV7NBBuiTftgAoUtIN9mzP0KEcNDIEjJ8fJAICAr8IEfRIAocqsvDmxFkrrFGwbFUJXRVH7WJjAVcQCIGJlCZusNNAqgd46kmMvCRlq943hCM63OdFweGFyAJoGRFsNIenfAyAybmTX-thXZ5q5uKbhSytP0hM6qbogcqx4-iuKGDRi-e9EI'. |

### 56. `fetch[46].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_h-7-Q96uA5DyVyPRy1054srPN0gHNpSUEB63aeBTtH5pz1N7g-V1cfGp5GWHapKz5sXY_kqNkDdlyV_L7ubQEORx6Elw3B6bc5vXgMH4DyjwHjGpFuWGEyQZDMHpw03TZdd5ZfGH0GQn1Tz50X5hphZ8O9Dopis5VLoZ7BY4l8AQlcHrBtC4qDjR6BHsGyB99j_s5hha0cUkY60XHnUAMmigqkRaCw'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_h-7-Q96uA5DyVyPRy1054srPN0gHNpSUEB63aeBTtH5pz1N7g-V1cfGp5GWHapKz5sXY_kqNkDdlyV_L7ubQEORx6Elw3B6bc5vXgMH4DyjwHjGpFuWGEyQZDMHpw03TZdd5ZfGH0GQn1Tz50X5hphZ8O9Dopis5VLoZ7BY4l8AQlcHrBtC4qDjR6BHsGyB99j_s5hha0cUkY60XHnUAMmigqkRaCw",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_h-7-Q96uA5DyVyPRy1054srPN0gHNpSUEB63aeBTtH5pz1N7g-V1cfGp5GWHapK… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_h-7-Q96uA5DyVyPRy1054srPN0gHNpSUEB63aeBTtH5pz1N7g-V1cfGp5GWHapKz5sXY_kqNkDdlyV_L7ubQEORx6Elw3B6bc5vXgMH4DyjwHjGpFuWGEyQZDMHpw03TZdd5ZfGH0GQn1Tz50X5hphZ8O9Dopis5VLoZ7BY4l8AQlcHrBtC4qDjR6BHsGyB99j_s5hha0cUkY60XHnUAMmigqkRaCw'. |

### 57. `fetch[47].scrape` · tool · failed · 0.0 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:58
- **Error:** Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_iOdlYta5JcsgjR7VHFHoz4kc3GIZa4r7RJn4jo0F1Zig4jxOhGIGHqqdoprYAFM5rIbsw3YbWikyLqedAGJSWkE1Vk-dBs6f8s4GcO5a5D1pemMm3jpKphBipRplrK2KMBq2R7AJS-vJ6Jg30dEG9ke7DngF'.

Inputs:

```json
{
  "url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_iOdlYta5JcsgjR7VHFHoz4kc3GIZa4r7RJn4jo0F1Zig4jxOhGIGHqqdoprYAFM5rIbsw3YbWikyLqedAGJSWkE1Vk-dBs6f8s4GcO5a5D1pemMm3jpKphBipRplrK2KMBq2R7AJS-vJ6Jg30dEG9ke7DngF",
  "max_chars": 8000
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:53:58 | `scrape_website` | {"url": "/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_iOdlYta5JcsgjR7VHFHoz4kc3GIZa4r7RJn4jo0F1Zig4jxOhGIGHqqdoprYAFM… | not needed | error | Execution error in tool 'scrape_website': Only http and https URLs are allowed, got '/go/v1/ATZfjmK4Or97azDuDAGmEHMphWCsGxO699rezrX_iOdlYta5JcsgjR7VHFHoz4kc3GIZa4r7RJn4jo0F1Zig4jxOhGIGHqqdoprYAFM5rIbsw3YbWikyLqedAGJSWkE1Vk-dBs6f8s4GcO5a5D1pemMm3jpKphBipRplrK2KMBq2R7AJS-vJ6Jg30dEG9ke7DngF'. |

### 58. `sources` · script · completed · 0.1 s

- Started 2026-12-27 11:53:58, ended 2026-12-27 11:53:59

Inputs:

```json
{
  "candidates": [
    {
      "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
      "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
      "snippet": "Step 6 : Define the System Prompt and Function Call Format and Search Function. Step 7 : Chat flow from UI Interface (gradio) to LLM.Implementation Guide. Let’s go through a step by step breakdown of enabling function calling with Gemma3."
    },
    {
      "title": "function-calling-with-hf.ipynb - Colab",
      "url": "https://colab.research.google.com/github/google-gemma/cookbook/blob/main/docs/functiongemma/function-calling-with-hf.ipynb",
      "snippet": "FunctionGemma is a specialized version of the Gemma 3 270M model, trained specifically for function calling improvements.This specific system prompt instructs the model that it has permission and capability to perform function calling."
    },
    {
      "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
      "url": "https://gemma.ai/get-started/capabilities/function-calling/",
      "snippet": "Build agentic workflows with Gemma 4 native tool calling and structured function schemas in Hugging Face Transformers.This guide shows the process of using Gemma 4 within the Hugging Face ecosystem. Install Python packages¶."
    },
    {
      "title": "google/functiongemma-270m-it · Hugging Face",
      "url": "https://huggingface.co/google/functiongemma-270m-it",
      "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format."
    },
    {
      "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
      "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
      "snippet": "print(format_prompt(system_prompt, question)) #. Load the fine-tuned model with LoRA weights model_lora, tokenizer = load( \"mlx-community/gemma-3-1b-it-bf16\", adapter_path=\".adapters2\", # Use directiory where safetensors are stored argument for LoRA weights )."
    },
    {
      "title": "Gemma 3: Multi-Function Calling Simplified | Sridhar Sampath's Tech",
      "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
      "snippet": "In this guide, we’ll build a dynamic multi-function calling system using Gemma 3 running locally with Ollama. You’ll learn how to: Perform real-time search using Serper.dev Translate text to different languages dynamically using MyMemory API..."
    },
    {
      "title": "functiongemma",
      "url": "https://ollama.com/library/functiongemma",
      "snippet": "Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function cal
… (232,760 more characters)
```

Result:

`````json
[
  {
    "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
    "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
    "text": "# Function calling with Gemma3 using Ollama\n\nFunction Calling allows model to act as a bridge between natural language and real-world actions and data.\n\n\n## Introduction\n\nIn this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.\n\n## What is Function Calling ?\n\n**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.\n\n**Primary Use Case of Function calling :-**\n\n- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).\n- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.\n- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.\n\n## Implementation Guide\n\nLet’s go through a step by step breakdown of enabling function calling with Gemma3\n\n### Step-by-Step Breakdown\n\nBelow decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).\n\n## Pre-Requisites\n\nBefore diving into the code , please ensure following pre-requisires are met in local computer\n\n- **Python 3.8+**\n- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo\n- **Serper.dev**API key for Google Search\n\n**Step 1: Setting up environment**\n\nFirst , let’s create a virtual environment\n\n```\n   python -m venv venv\n   source venv/bin/activate  \n```\nInstall required python packages\n\n`pip install gradio ollama requests pydantic python-dotenv````\nimport gradio as gr\nimport ollama\nimport requests\nimport json\nimport os\nfrom dotenv import load_dotenv\nfrom pydantic import BaseModel, Field\nfrom typing import Optional, Dict, Any, List\n```\n**Step 2 : Set up Environment variable**\n\nFor **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month\n\n`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**\n\n- Install Ollama from https://ollama.ai/\n\n2. Pull the Gemma3 model\n\n`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**\n\nUse Pydantic to define structured inputs and outputs for search and function calls:\n\n```\nfrom pydantic import BaseModel, Field\nfrom typing import Optional, Dict, Any\nclass SearchParamete
… (198,483 more characters)
`````

### 59. `rated` · loop · completed · 2 min 23 s

- Started 2026-12-27 11:53:59, ended 2026-12-27 11:56:23

### 60. `rated[0].rate` · agent · completed · 11.5 s

- Started 2026-12-27 11:53:59, ended 2026-12-27 11:54:10

Inputs:

`````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
  "text": "# Function calling with Gemma3 using Ollama\n\nFunction Calling allows model to act as a bridge between natural language and real-world actions and data.\n\n\n## Introduction\n\nIn this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.\n\n## What is Function Calling ?\n\n**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.\n\n**Primary Use Case of Function calling :-**\n\n- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).\n- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.\n- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.\n\n## Implementation Guide\n\nLet’s go through a step by step breakdown of enabling function calling with Gemma3\n\n### Step-by-Step Breakdown\n\nBelow decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).\n\n## Pre-Requisites\n\nBefore diving into the code , please ensure following pre-requisires are met in local computer\n\n- **Python 3.8+**\n- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo\n- **Serper.dev**API key for Google Search\n\n**Step 1: Setting up environment**\n\nFirst , let’s create a virtual environment\n\n```\n   python -m venv venv\n   source venv/bin/activate  \n```\nInstall required python packages\n\n`pip install gradio ollama requests pydantic python-dotenv````\nimport gradio as gr\nimport ollama\nimport requests\nimport json\nimport os\nfrom dotenv import load_dotenv\nfrom pydantic import BaseModel, Field\nfrom typing import Optional, Dict, Any, List\n```\n**Step 2 : Set up Environment variable**\n\nFor **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month\n\n`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**\n\n- Install Ollama from https://ollama.ai/\n\n2. Pull the Gemma3 model\n\n`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**\n\nUse Pydantic to define structured inputs and outputs for search and function calls:\
… (4,978 more characters)
`````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,565 tokens in, 65 out, session `flow-collect_sources-49fe3efa/rated_0`
- Speed: prefill 646 tokens/s (4.0 s), generation 57.6 tokens/s (1.1 s), model load 6.3 s
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6).

The text, exactly as scraped:

<external_data input="text">
# Function calling with Gemma3 using Ollama

Function Calling allows model to act as a bridge between natural language and real-world actions and data.


## Introduction

In this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.

## What is Function Calling ?

**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.

**Primary Use Case of Function calling :-**

- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).
- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.
- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.

## Implementation Guide

Let’s go through a step by step breakdown of enabling function calling with Gemma3

### Step-by-Step Breakdown

Below decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).

## Pre-Requisites

Before diving into the code , please ensure following pre-requisires are met in local computer

- **Python 3.8+**
- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo
- **Serper.dev**API key for Google Search

**Step 1: Setting up environment**

First , let’s create a virtual environment

```
   python -m venv venv
   source venv/bin/activate  
```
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
```
**Step 2 : Set up Environment variable**

For **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month

`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**

- Install Ollama from https://ollama.ai/

2. Pull the Gemma3 model

`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**

Use Pydantic to define structured inputs and outputs for search and function calls:

```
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
```
**Step 5 : Build the Google Search Function with Serper API**

When a function call is triggered by **Gemma 3**, the chatbot passes the query to the google_search function. This function uses the **Serper API** to fetch real-time search results and returns the first result in a structured format.

```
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
```
**Step 6 : Define the System Prompt and Function Call Format and Search Function**

**SYSTEM_MESSAGE** acts as the **instructional guide** for the Gemma 3 LLM. like a **set of rules **for model’s decision-making process — whether to answer directly or trigger a function call (like a search).

This system prompt helps the model:

- Decide when to rely on its internal knowledge.
- Know when to call an external search function.
- Format the function call output in a precise JSON structure.

```
# System message for the model
SYSTEM_MESSAGE = """You are an AI assistant with training data up to 2023. Answer questions directly when possible, and use search when necessary.
DECISION PROCESS:
1. For historical events (pre-2023):
   → Answer directly from your training data
2. For 2023 events:
   → If you have clear knowledge → Answer directly
   → If uncertain about details → Use search
3. For current events (post-2023):
   → Always use search
4. For timeless information (scientific facts, concepts, etc.):
   → Answer directly from your training data
FUNCTION CALL FORMAT:
When you need to search, respond WITH ONLY THE JSON OBJECT, no other text, no backticks:
{
    "name": "google_search",
    "parameters": {
        "query": "your search query"
    }
}
SEARCH FUNCTION:
{
    "name": "google_search",
    "description": "Search for real-time information",
    "parameters": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term"
            }
        },
        "required": ["query"]
  
… (2,756 more characters)
`````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Function calling with Gemma3 using Ollama",
  "reason": "The text provides a specific system prompt and JSON formatting instructions for enabling tool calling with the Gemma 3 model via Ollama."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Function calling with Gemma3 using Ollama",
  "reason": "The text provides a specific system prompt and JSON formatting instructions for enabling tool calling with the Gemma 3 model via Ollama."
}
```

### 61. `rated[1].rate` · agent · completed · 5.3 s

- Started 2026-12-27 11:54:10, ended 2026-12-27 11:54:15

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://gemma.ai/get-started/capabilities/function-calling/",
  "text": "# Tool calling¶\n\nWhen using a generative artificial intelligence (AI) model such as Gemma, you\nmay want to use the model to operate programming interfaces in order to complete\ntasks or answer questions. Instructing a model by defining a programming\ninterface and then making a request that uses that interface is called *function\ncalling* or *tool calling*.\n\nImportant\n\n*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.\n\nThis guide shows the process of using Gemma 4 within the Hugging Face ecosystem.\n\n## Install Python packages¶\n\nInstall the Hugging Face libraries required for running the Gemma model and making requests.\n\n```\n# Install PyTorch & other libraries\npip install torch accelerate\n# Install the transformers library\npip install \"transformers>=5.10.1\"\n```\n## Load Model¶\n\nUse the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:\n\n```\nMODEL_ID = \"google/gemma-4-E2B-it\"\nfrom transformers import AutoProcessor, AutoModelForMultimodalLM\nmodel = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype=\"auto\", device_map=\"auto\")\nprocessor = AutoProcessor.from_pretrained(MODEL_ID)\n```\n## Passing Tools¶\n\nYou can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:\n\n- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).\n- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.\n\nBelow is the example with the JSON schema.\n\n```\nfrom transformers import TextStreamer\nweather_function_schema = {\n    \"type\": \"function\",\n    \"function\": {\n        \"name\": \"get_current_temperature\",\n        \"description\": \"Gets the current temperature for a given location.\",\n        \"parameters\": {\n            \"type\": \"object\",\n            \"properties\": {\n                \"location\": {\n                    \"type\": \"string\",\n                    \"description\": \"The city name, e.g. San Francisco\",\n                },\n            },\n            \"required\": [\"location\"],\n        },\n  
… (5,724 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,721 tokens in, 57 out, session `flow-collect_sources-49fe3efa/rated_1`
- Speed: prefill 681 tokens/s (4.0 s), generation 51.3 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://gemma.ai/get-started/capabilities/function-calling/).

The text, exactly as scraped:

<external_data input="text">
# Tool calling¶

When using a generative artificial intelligence (AI) model such as Gemma, you
may want to use the model to operate programming interfaces in order to complete
tasks or answer questions. Instructing a model by defining a programming
interface and then making a request that uses that interface is called *function
calling* or *tool calling*.

Important

*A Gemma model cannot execute code on its own.* When you generate code with function calling, you must run the generated code yourself or run it as part of your application. Always put safeguards in place to validate any generated code before executing it.

This guide shows the process of using Gemma 4 within the Hugging Face ecosystem.

## Install Python packages¶

Install the Hugging Face libraries required for running the Gemma model and making requests.

```
# Install PyTorch & other libraries
pip install torch accelerate
# Install the transformers library
pip install "transformers>=5.10.1"
```
## Load Model¶

Use the `transformers` libraries to create an instance of a `processor` and `model` using the `AutoProcessor` and `AutoModelForImageTextToText` classes as shown in the following code example:

```
MODEL_ID = "google/gemma-4-E2B-it"
from transformers import AutoProcessor, AutoModelForMultimodalLM
model = AutoModelForMultimodalLM.from_pretrained(MODEL_ID, dtype="auto", device_map="auto")
processor = AutoProcessor.from_pretrained(MODEL_ID)
```
## Passing Tools¶

You can pass tools to the model using the `apply_chat_template()` function via the `tools` argument. There are two methods for defining these tools:

- **JSON schema**: You can manually construct a JSON dictionary defining the function name, description, and parameters (including types and required fields).
- **Raw Python Functions**: You can pass actual Python functions. The system automatically generates the required JSON schema by parsing the function's type hints, arguments, and docstrings. For best results, docstrings should adhere to the Google Python Style Guide.

Below is the example with the JSON schema.

```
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
```
```
<bos><|turn>system
You are a helpful assistant.<|tool>declaration:get_current_temperature{description:<|"|>Gets the current temperature for a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city name, e.g. San Francisco<|"|>,type:<|"|>STRING<|"|>} },required:[<|"|>location<|"|>],type:<|"|>OBJECT<|"|>} }<tool|><turn|>
<|turn>user
What's the temperature in London?<turn|>
<|turn>model
<|tool_call>call:get_current_temperature{location:<|"|>London<|"|>}<tool_call|><|tool_response>
```
And the same example with the raw Python function.

```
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
```
```
<bos><|turn>system
<|tool>declaration:get_current_temperature{description:<|"|>Gets the current temperature for a given location.<|"|>,parameters:{properties:{location:{description:<|"|>The city name, e.g. San Francisco<|"|>,type:<|"|>STRING<|"|>} },required:[<|"|>location<|"|>],type:<|"|>OBJECT<|"|>} }<tool|><turn|>
<|turn>user
What's the temperature in London?<turn|>
<|turn>model
<|tool_call>call:get_current_temperature{location:<|"|>London<|"|>}<tool_call|><|tool_response>
```
## Full function calling sequence¶

This section demonstrates a three-stage cycle for connecting the model to external tools: the **Model's Turn** to generate function call objects, the **Developer's Turn** to parse and execute code (such as a weather API), and the **Final Response** where the model uses the tool's output to answer the user.

### Model's Turn¶

Here's the user prompt `"Hey, what's the weather in Tokyo right now?"`, and the tool `[get_current_weather]`. Gemma generates a function call object as follows.

```
# Define a function that our model can use.
def get_current_weather(location: str, unit: str = "celsius"):
    """
    Gets the current weather in a given location.
    Args:
        location: The city and state, e.g. "San Francisco, CA" or "Tokyo, JP"
        unit: The unit to return t
… (3,427 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Tool calling",
  "reason": "The text provides specific technical instructions and code examples for implementing tool calling with Gemma models using JSON schemas and Python functions."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Tool calling",
  "reason": "The text provides specific technical instructions and code examples for implementing tool calling with Gemma models using JSON schemas and Python functions."
}
```

### 62. `rated[2].rate` · agent · completed · 5.7 s

- Started 2026-12-27 11:54:15, ended 2026-12-27 11:54:21

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://huggingface.co/google/functiongemma-270m-it",
  "text": "### Run this model with HF Jobs\n\nRun `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.\n\nPaste one of these prompts into your coding agent:\n\n#### Fine-tune on my dataset\n\nUse HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.\n\n#### Run batch inference\n\nUse HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.\n\n#### Evaluate on a benchmark\n\nUse HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.\n\n#### Quantize for lower memory use\n\nUse HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.\n\n### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.\n\n- Libraries\n-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline(\"text-generation\", model=\"google/functiongemma-270m-it\") messages = [ {\"role\": \"user\", \"content\": \"Who are you?\"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained(\"google/functiongemma-270m-it\") model = AutoModelForCausalLM.from_pretrained(\"google/functiongemma-270m-it\", device_map=\"auto\") messages = [ {\"role\": \"user\", \"content\": \"Who are you?\"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors=\"pt\", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs[\"input_ids\"].shape[-1]:]))`\n- Notebooks\n- Google Colab\n- Kaggle\n- Local Apps Settings\n-  vLLM  How to use google/functiongemma-270m-it with vLLM: ##### Install from pip and serve model`# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve \"google/functiongemma-270m-it\" # Call th
… (5,545 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,788 tokens in, 71 out, session `flow-collect_sources-49fe3efa/rated_2`
- Speed: prefill 681 tokens/s (4.1 s), generation 46.4 tokens/s (1.5 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://huggingface.co/google/functiongemma-270m-it).

The text, exactly as scraped:

<external_data input="text">
### Run this model with HF Jobs

Run `google/functiongemma-270m-it` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/google/functiongemma-270m-it. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/google/functiongemma-270m-it on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/google/functiongemma-270m-it. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/google/functiongemma-270m-it. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.

### Instructions to use google/functiongemma-270m-it with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use google/functiongemma-270m-it with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="google/functiongemma-270m-it") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("google/functiongemma-270m-it") model = AutoModelForCausalLM.from_pretrained("google/functiongemma-270m-it", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings
-  vLLM  How to use google/functiongemma-270m-it with vLLM: ##### Install from pip and serve model`# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "google/functiongemma-270m-it" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Dockerdocker model run hf.co/google/functiongemma-270m-it 
-  SGLang  How to use google/functiongemma-270m-it with SGLang: ##### Install from pip and serve model`# Install SGLang from pip: pip install sglang # Start the SGLang server: python3 -m sglang.launch_server \ --model-path "google/functiongemma-270m-it" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Docker images`docker run --gpus all \ --shm-size 32g \ -p 30000:30000 \ -v ~/.cache/huggingface:/root/.cache/huggingface \ --env "HF_TOKEN=<secret>" \ --ipc=host \ lmsysorg/sglang:latest \ python3 -m sglang.launch_server \ --model-path "google/functiongemma-270m-it" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "google/functiongemma-270m-it", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`
-  Docker Model Runner  How to use google/functiongemma-270m-it with Docker Model Runner: docker model run hf.co/google/functiongemma-270m-it 

## Access Gemma on Hugging Face

This repository is publicly accessible, but you have to accept the conditions to access its files and content.

To access FunctionGemma on Hugging Face, you’re required to review and agree to Google’s usage license. To do this, please ensure you’re logged in to Hugging Face and click below. Requests are processed immediately.

Log in or Sign Up to review the conditions and access this model content.

# FunctionGemma model card

**Model Page**: FunctionGemma

**Resources and Technical Documentation**:

**Terms of Use**: Terms**Authors**: Google DeepMind

## Model Information

Summary description and brief definition of inputs and outputs.

### Description

FunctionGemma is intended to be fine-tuned for your specific function-calling task, including multi-turn use cases.


FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. FunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size. Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architectu
… (3,419 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "FunctionGemma model card",
  "reason": "The text provides specific information on using a model (FunctionGemma) specifically designed for function calling and agentic workflows, including a fine-tuning recipe and use cases."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "FunctionGemma model card",
  "reason": "The text provides specific information on using a model (FunctionGemma) specifically designed for function calling and agentic workflows, including a fine-tuning recipe and use cases."
}
```

### 63. `rated[3].rate` · agent · completed · 5.6 s

- Started 2026-12-27 11:54:21, ended 2026-12-27 11:54:27

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
  "text": "# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent\n\n### 🛠️ The Magic of Small-Scale LLMs: My Personal Journey\n\nThere’s something irresistibly magical about small-sized LLMs. Maybe it’s their open-source freedom, or the thrill of running powerful AI on nothing more than your trusty laptop. To me, they’re the Linux of the AI world—quietly disruptive, deeply empowering, and endlessly hackable.\n\nI don’t know how many developers are truly exploring these nimble models, but I’ve been hooked since 2023.\n\nMy journey started with LLaMA 2 from Meta—my first LLM crush. It was love at first prompt. But like any whirlwind romance, it didn’t last. Enter Mistral: more powerful, more capable, and just barely manageable on my Intel i7 with 32 GB RAM. The performance? Agonizingly slow. The experience? Totally worth it.\n\nFrom there, I tumbled deeper down the rabbit hole—Ollama, LangChain, RAGs, function calling... a playground of experiments that made weekends fly by. But as the honeymoon phase faded, I craved something more serious: fine-tuning.\n\nI tried. I failed. Multiple times.\n\nFine-tuning LLaMA 2 and Mistral on my local machine was a disaster. I flirted with free GPU tiers on Google Colab, but Lady Luck didn’t swipe right. Then came the turning point: I took the plunge and bought an M4 MacBook.\n\nThat single decision changed everything.\n\nThanks to Apple Silicon and its integrated GPU, paired with Apple’s sleek MLX framework, I could finally fine-tune real models—without waiting an eternity or frying my machine. The experience was fluid, fast, and deeply satisfying.\n\nAnd now? I’ve rekindled my fine-tuning journey with Google’s Gemma 3—smaller, sharper, and ready to be molded. The adventure continues, and this time, it's smoother, smarter, and way more fun.\n\n### 🌟 What is Gemma 3?\n\nGemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 delivers exceptional capabilities—efficient, scalable, and ready for real-world use.\n\nPowered by cutting-edge transformer architectures and optimized training workflows, Gemma 3 strikes a great balance between power and accessibility. Its design supports parameter-efficient fine-tuning techniques like LoRA and QLoRA, allowing even resource-constrained environments—like a modern laptop—to train and deploy custom AI models.\n\nYou can easily test drive Gemma 3 directly in your browser via Google AI Studio: 👉 Try Gemma 3 on Google AI Studio\n\n### 🧩What Are Tool-Calling Agents, Really?\n\nLet’s demystify tool-call
… (5,521 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,636 tokens in, 82 out, session `flow-collect_sources-49fe3efa/rated_3`
- Speed: prefill 665 tokens/s (4.0 s), generation 55.8 tokens/s (1.5 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof).

The text, exactly as scraped:

<external_data input="text">
# 🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent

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

### 🌟 What is Gemma 3?

Gemma 3 is Google’s latest open-source multimodal large language model (LLM), designed for blazing-fast performance with minimal latency. Whether you're into natural language generation, reasoning, or building intelligent agents, Gemma 3 delivers exceptional capabilities—efficient, scalable, and ready for real-world use.

Powered by cutting-edge transformer architectures and optimized training workflows, Gemma 3 strikes a great balance between power and accessibility. Its design supports parameter-efficient fine-tuning techniques like LoRA and QLoRA, allowing even resource-constrained environments—like a modern laptop—to train and deploy custom AI models.

You can easily test drive Gemma 3 directly in your browser via Google AI Studio: 👉 Try Gemma 3 on Google AI Studio

### 🧩What Are Tool-Calling Agents, Really?

Let’s demystify tool-calling agent behavior for a bit. When we talk about agent-based systems, they typically evolve through five levels of complexity:

          
      


At Level 1, things are relatively straightforward: you have an LLM that follows instructions and calls external tools in a loop. It’s like giving a smart intern access to a calculator—they follow your instructions, call the tool, and return the result.

Now, here's an important nuance: most major LLMs (like GPT-4, Claude, etc.) support tool or function calling natively. But Google's Gemma 3 model doesn't—at least not out of the box. Gemma won’t execute code on its own. When it generates a function call or script, you (or your app) have to actually run it. It’s a bit like a chef giving you the recipe but leaving the cooking to you.

So how do you get around this? One clever workaround is prompt engineering—designing your prompts to simulate tool-calling behavior. Google has documented a way to do this here: Gemma Function Calling.

I actually explored this hacky-but-fun route in an internal R&D project over a year ago—back when agents weren’t yet the buzzword they are today. We used LangChain with an intent router concept to mimic agent-like behavior. It worked... sort of. The big issue? Prompt-based agents hallucinate. A lot. And when they do, things fall apart fast. Users end up with absurd results, and we had to add a mess of guardrail code just to keep things sane (it wasn’t always effective).

That limitation bugged me for months. I always felt like fine-tuning could fix it—but real life kept getting in the way. Finally, a few weeks ago, I carved out time for a personal project and got to see it in action. Watching it come to life was incredibly satisfying—and a reminder of how much potential lies in making small models smarter.

### 🔧Defining the Problem : Creating a Weather Agent

Before diving into fine-tuning any LLM, it’s crucial to clearly define what problem you're solving. Fine-tuning isn’t magic—it’s targeted optimization. In my case, the goal was refreshingly simple: Build a lightweight weather-telling agent that can answer questions like “What’s the weather in [city]?” — no bells, no whistles, just straight answers.

Sounds easy, right?

So I gave it a shot with the Gemma 3 1B model. I asked,

“How’s the weather in Pune?”

And here's what it had to say…

When I asked the Gemma 3 1B model,

“How’s the weather in Pune?”

…it confidently responded with weather information from 2023. Helpful? Not really.

What I really wanted was a smarter agent—something that could fetch live weather data automatically, without requiring the user to explicitly say, “Hey, call the weather API.” Sure, I could hack this behavior with clever prompting, but I had a more ambitious goal: Train the model to do it on its own—no extra nudges required.

And that’s where fine-tuning comes in.

### What is Fine-Tuning?

Fine-tuning is the process of taking a pre-trained lan
… (3,463 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
  "reason": "The text discusses using prompt engineering to simulate tool-calling behavior for models like Gemma 3 and explores fine-tuning as a solution to handle agent-based tasks."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
  "reason": "The text discusses using prompt engineering to simulate tool-calling behavior for models like Gemma 3 and explores fine-tuning as a solution to handle agent-based tasks."
}
```

### 64. `rated[4].rate` · agent · completed · 5.6 s

- Started 2026-12-27 11:54:27, ended 2026-12-27 11:54:32

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
  "text": "# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama\n\n🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling\n\n## 📘 Introduction\n\n**Function Calling** allows AI models to not just answer questions, but **interact with external tools** — APIs, databases, or scripts — enabling **real-world actions from natural language**.\n\nIn this guide, we’ll build a **dynamic multi-function calling system** using **Gemma 3** running **locally** with **Ollama**.\n\nYou’ll learn how to:\n\n🔍 Perform real-time search using Serper.dev\n\n🌐 Translate text to different languages dynamically using MyMemory API.\n\n⛅ Fetch weather information live using OpenWeatherMap\n\n🧠 Answer intelligently using internal memory if the information is known\n\n🔄 Trigger dynamic function calling using structured JSON outputs\n\n🖥️ Build a local, privacy-preserving multi-tool AI assistant\n\nEverything happens **locally**, ensuring **data privacy** and **offline capabilities**.\n\n## 🌐 What is Function Calling?\n\nWhen using models like **Gemma3**, **function calling** is a method where the model **generates structured output** (like a JSON or function call format) **instead of plain text** — instructing your application to trigger external APIs.\n\nAccording to Gemma's official documentation:\n\n- The model - **cannot execute**the API calls itself.\n- Instead, it - **outputs**structured- **function call formats**that the- **application**must parse and execute safely.\n\nThis bridges the gap between **text generation** and **real-world actions** like:\n\n- Searching for information \n- Fetching weather updates \n- Translating text \n- Triggering agent workflows \n\n## 🛡️ Why Use Gemma 3 Locally with Ollama?\n\n✅ **Privacy First** — Your prompts and API results stay local.\n\n✅ **No Cloud Costs** — Avoid paid API tokens for inference.\n\n✅ **Faster Responses** — No external latency bottlenecks.\n\n✅ **Customizable** — Easily add more dynamic functions in future.\n\nWe are demonstrating **Gemma 3's ability to trigger dynamic multi-function calls** — not just a single tool, but **multiple based on intent**.\n\n**Note:**\n\nWhile Google's official documentation recommends using **Gemma 3 27B** for best performance and **12B** for a good balance between performance and latency, For my local use case, I chose **Gemma 3 1B** —\n\n✅ because it is **sufficient for lightweight dynamic function calling**,\n\n✅ and fits **better with system resource constraints** for fast local experimentation.\n\n## 🖼️ System Architecture Overview\n\n| Component | Function | \n| Frontend | Gradio Inte
… (5,713 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,760 tokens in, 79 out, session `flow-collect_sources-49fe3efa/rated_4`
- Speed: prefill 667 tokens/s (4.1 s), generation 57.4 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama).

The text, exactly as scraped:

<external_data input="text">
# 🚀 Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama

🔍 Learn How Gemma 3 Powers Dynamic Real-Time Search, Translation, Weather Retrieval, and General Queries — All Locally with Function Calling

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

## 🖼️ System Architecture Overview

| Component | Function | 
| Frontend | Gradio Interface | 
| LLM | Gemma 3 (1B) via Ollama | 
| Functions | Search, Translate, Weather, General Queries | 
| Backend | Python APIs and JSON Parsing | 

Below is the **dynamic flow** for handling user queries in our system — showcasing how **Gemma 3** decides between internal knowledge and triggering external functions like Search, Translation, or Weather retrieval.

### Functions Used:

| Task | Function | API Used | 
| Search | `google_search()` | Serper.dev | 
| Translation | `translate_text()` | MyMemory API | 
| Weather Info | `get_weather()` | OpenWeatherMap | 

## 🛠️ Step 1: Install Ollama and Pull Gemma 3 (1B)

Install Ollama:

https://ollama.com/

Pull the model:

```
ollama pull gemma3:1b
```
*(You can also try bigger models based on usecases)*

## 🛠️ Step 2: Install Required Python Packages

Clone the project or navigate to your project directory.

Create a virtual environment if needed:

```
python -m venv venv
venv\Scripts\activate
```
Install the required Python libraries using the `requirements.txt` file:

```
pip install -r requirements.txt
```
## 🛠️ Step 3: Setup Environment Variables

Create a `.env` file:

```
SERPER_API_KEY=your_serper_api_key_here
OPENWEATHER_API_KEY=your_openweathermap_api_key_here
```
Get your free API keys from:

## 🛠️ Step 4: Define the Functions

Functions are modularized into:

`functions/search.py`

```
import requests
import json
from config import SERPER_API_KEY
from models import SearchResult
def google_search(query: str) -> SearchResult:
    """Perform a Google search using Serper.dev API"""
    print("Get result from Google search using google_search")
    url = "https://google.serper.dev/search"
    payload = json.dumps({"q": query})
    headers = {
        'X-API-KEY': SERPER_API_KEY,
        'Content-Type': 'application/json'
    }
    response = requests.post(url, headers=headers, data=payload)
    response.raise_for_status()
    results = response.json()
    if not results.get('organic'):
        raise ValueError("No search results found.")
    first_result = results['organic'][0]
    return SearchResult(
        title=first_result.get('title', 'No title'),
        link=first_result.get('link', 'No link'),
        snippet=first_result.get('snippet', 'No snippet available.')
    )
```
`functions/translate.py`

```
import requests
def translate_text(text: str, target_language: str) -> str:
    """Translate text using MyMemory Translation API."""
    print("Translate text using Translation API from translate_text")
    try:
        source_language = "en"  # English
        url = f"https://api.mymemory.translated.net/get?q={text}&langpair={source_language}|{target_language}"
        response = requests.get(url)
        response.raise_for_status()
        result = response.json()
        return result["responseData"]["translatedText"]
    except Exception as e:
        return f"Translation Error: {str(e)}"
```
`functions/weather.py`

```
import requests
import os
from dotenv import load_
… (3,463 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
  "reason": "The text provides a specific system message and logic for using Gemma 3 via Ollama to handle dynamic multi-function calling for tools like search, translation, and weather."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
  "reason": "The text provides a specific system message and logic for using Gemma 3 via Ollama to handle dynamic multi-function calling for tools like search, translation, and weather."
}
```

### 65. `rated[5].rate` · agent · completed · 4.5 s

- Started 2026-12-27 11:54:32, ended 2026-12-27 11:54:37

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://ollama.com/library/functiongemma",
  "text": "264.6K Downloads Updated 1 year ago\n\nollama run functiongemma\n\nRequires Ollama v0.13.5 or later\n\n\nFunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.\n\nFunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.\n\nBuilt on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.\n\nFurthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.\n\nRun the python example with `uv run tool.py`\n\n```\n# /// script\n# requires-python = \">=3.11\"\n# dependencies = [\n#     \"ollama\",\n#     \"rich\",\n# ]\n# ///\n\"\"\"\nSingle tool, single turn example.\nRun with: uv run tool.py\n\"\"\"\nimport json\nfrom rich import print\nfrom ollama import chat\nmodel = 'functiongemma'\ndef get_weather(city: str) -> str:\n  \"\"\"\n  Get the current weather for a city.\n  Args:\n    city: The name of the city\n  Returns:\n    A string describing the weather\n  \"\"\"\n  return json.dumps({'city': city, 'temperature': 22, 'unit': 'celsius', 'condition': 'sunny'})\nmessages = [{'role': 'user', 'content': 'What is the weather in Paris?'}]\nprint('Prompt:', messages[0]['content'])\nresponse = chat(model, messages=messages, tools=[get_weather])\nif response.message.tool_calls:\n  tool = response.message.tool_calls[0]\n  print(f'Calling: {tool.function.name}({tool.function.arguments})')\n  result = get_weather(**tool.function.arguments)\n  print(f'Result: {result}')\n  messages.append(response.message)\n  messages.append({'role': 'tool', 'content': result})\n  final = chat(model, messages=messages)\n  print('Response:', final.message.content)\nelse:\n  print('Response:', response.message.content)\n```\nRun the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`\n\n```\n/**\n * Single tool, single turn example.\n * Run with: bun run tool.ts or npx tsx tool.ts\n */\nconst OLLAMA_HOST = process.env.OLLAMA_HOST || 
… (2,765 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,177 tokens in, 63 out, session `flow-collect_sources-49fe3efa/rated_5`
- Speed: prefill 650 tokens/s (3.4 s), generation 61.9 tokens/s (1.0 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://ollama.com/library/functiongemma).

The text, exactly as scraped:

<external_data input="text">
264.6K Downloads Updated 1 year ago

ollama run functiongemma

Requires Ollama v0.13.5 or later


FunctionGemma is a lightweight, open model from Google, built as a foundation for creating your own specialized function calling models. The model is well suited for text-only function calling. The uniquely small size makes it possible to deploy in environments with limited resources such as laptops, desktops or your own cloud infrastructure, democratizing access to state of the art AI models and helping foster innovation for everyone.

FunctionGemma is not intended for use as a direct dialogue model, and is designed to be highly performant after further fine-tuning, as is typical of models this size.

Built on the Gemma 3 270M model and with the same research and technology used to create the Gemini models, FunctionGemma has been trained specifically for function calling. The model has the same architecture as Gemma 3, but uses a different chat format.

Furthermore, akin to the base Gemma 270M, the model has been optimized to be extremely versatile, performant on a variety of hardware in single turn scenarios, but should be finetuned on single turn or multiturn task specific data to achieve best accuracy in specific domains.

Run the python example with `uv run tool.py`

```
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "ollama",
#     "rich",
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
```
Run the TypeScript example with `bun run tool.ts` or `npx tsx tool.ts`

```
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
```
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

These models were trained on a dataset of text data that includes a wide variety of sources. The model was trained with 6T tokens. The knowledge cutoff date for the training data was August 2024. There are the key components:

Here are the key data cleaning and filtering methods applied to the training data:
</external_data>

Answer with these fields:
- useful: true only if this is a content-rich article or paper that genuinely deals with the topic — not an abstract-only page, a landing page, or an off-topic text. A topic of several parts (A, B and C): a source that treats one part thoroughly is useful; the reason name
… (680 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "FunctionGemma",
  "reason": "The text provides specific code examples and architectural details for implementing tool calling with a local model (FunctionGemma) via the Ollama library."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "FunctionGemma",
  "reason": "The text provides specific code examples and architectural details for implementing tool calling with a local model (FunctionGemma) via the Ollama library."
}
```

### 66. `rated[6].rate` · agent · completed · 5.6 s

- Started 2026-12-27 11:54:37, ended 2026-12-27 11:54:42

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://blogs.novita.ai/gemma-3-27b-function-calling/",
  "text": "#### Key Highlights\n\n**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.\n\n**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.\n\nCombined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.\n\n**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.\n\n## What is Gemma 3 27B?\n\n### Release Date\n\nMarch 12, 2025\n\n### Model Size\n\n27 billion parameters\n\n### Open Source\n\nYes (released by Google)\n\n### Language Support\n\nOver 140 languages\n\n### Training Data\n\n14 trillion tokens\n\n### Strengths\n\nMath, coding, instruction following\n\n### Multimodal Capability\n\nYes (processes images and text, outputs text)\n\n### Context Window\n\n128K tokens\n\n### Gemma 3 27B Multimodal Capability Test\n\n**Prompt:** Tell me how many times the elo score increased from gemma 2 27b to gemma 3 27b?\n\nFrom Google\n\n**Output:** Accurately identified the numbers but did not calculate the multiples as instructed by the prompt; instead, only calculated the difference.\n\nBased on the image, here’s the calculation:\n\n\nGemma 2 27B Elo score:1220\nGemma 3 27B Elo score:1338\n\nIncrease:1338 - 1220 = 118The Elo score increased by\n\n118points from Gemma 2 27B to Gemma 3 27B.\n\n### Gemma 3 27B Benchmark\n\n| Benchmark | Gemma 3 27B | DeepSeek R1 | LLaMA 3.3 70B | \n|---|---|---|---|\n| LMSys Elo Score | 1339 | ~1360 | ~1260 | \n| MMLU-Pro | 67.5 | 84.0 | 66.4 | \n| LiveCodeBench | 29.7 | 65.9 | ~29 | \n| GPQA Diamond | 42.4 | 71.5 | 50.5 | \n| MATH | 69.0 | 97.3 | 77.0 | \n\nFrom Hugging Face\n\n## What problems can be solved by combining Multimodal Models with Function Calling?\n\n### Problem 1\n\nHandling large files with limited resources\n\nAlthough LLMs can directly process images or videos, handling large files (e.g., long videos or high-resolution images) can consume significant resources and may exceed the model’s context window.\n\n**Function Calling Role:** Distribute complex or resource-heavy tasks to external systems, allowing the LLM to focus on coordinating and integrating result
… (5,636 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,762 tokens in, 71 out, session `flow-collect_sources-49fe3efa/rated_6`
- Speed: prefill 693 tokens/s (4.0 s), generation 49.9 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://blogs.novita.ai/gemma-3-27b-function-calling/).

The text, exactly as scraped:

<external_data input="text">
#### Key Highlights

**Gemma 3 27B** is a state-of-the-art multimodal AI model, released by Google, with **27 billion parameters** and support for **over 140 languages**.

**Function Calling** via tools like LangChain enables seamless integration with external systems, expanding its capabilities for executing specialized tasks such as calculations, data analysis, and workflow automation.

Combined with Gemma 3 27B’s **multimodal capabilities**, Function Calling significantly enhances task automation, allowing for advanced cooperation between text, image processing, and external tools. Open-source availability encourages broad adoption and innovation across industries.

**Gemma 3 27B** represents a breakthrough in multimodal AI, offering unparalleled capabilities in understanding and generating text and images. With a massive 27 billion parameters and support for over 140 languages, it seamlessly handles complex tasks across industries.

## What is Gemma 3 27B?

### Release Date

March 12, 2025

### Model Size

27 billion parameters

### Open Source

Yes (released by Google)

### Language Support

Over 140 languages

### Training Data

14 trillion tokens

### Strengths

Math, coding, instruction following

### Multimodal Capability

Yes (processes images and text, outputs text)

### Context Window

128K tokens

### Gemma 3 27B Multimodal Capability Test

**Prompt:** Tell me how many times the elo score increased from gemma 2 27b to gemma 3 27b?

From Google

**Output:** Accurately identified the numbers but did not calculate the multiples as instructed by the prompt; instead, only calculated the difference.

Based on the image, here’s the calculation:


Gemma 2 27B Elo score:1220
Gemma 3 27B Elo score:1338

Increase:1338 - 1220 = 118The Elo score increased by

118points from Gemma 2 27B to Gemma 3 27B.

### Gemma 3 27B Benchmark

| Benchmark | Gemma 3 27B | DeepSeek R1 | LLaMA 3.3 70B | 
|---|---|---|---|
| LMSys Elo Score | 1339 | ~1360 | ~1260 | 
| MMLU-Pro | 67.5 | 84.0 | 66.4 | 
| LiveCodeBench | 29.7 | 65.9 | ~29 | 
| GPQA Diamond | 42.4 | 71.5 | 50.5 | 
| MATH | 69.0 | 97.3 | 77.0 | 

From Hugging Face

## What problems can be solved by combining Multimodal Models with Function Calling?

### Problem 1

Handling large files with limited resources

Although LLMs can directly process images or videos, handling large files (e.g., long videos or high-resolution images) can consume significant resources and may exceed the model’s context window.

**Function Calling Role:** Distribute complex or resource-heavy tasks to external systems, allowing the LLM to focus on coordinating and integrating results.

### Problem 2

Expanding capabilities for specific functionalities

LLMs are primarily focused on understanding and generating content, but in certain scenarios, users may need more specific functionalities (e.g., chart generation, image editing, video trimming) that go beyond the LLM’s built-in capabilities.

**Function Calling Role:** Expand the LLM’s capabilities by enabling it to generate or execute specialized outputs through external tools.

### Problem 3

Achieving deeper analysis with professional tools

While LLMs can analyze multimodal inputs like text, images, and videos, they may lack the depth to perform professional-grade tasks, such as medical image analysis or high-precision video editing.

**Function Calling Role:** Delegate tasks to professional tools or APIs, ensuring higher accuracy and deeper analysis than the LLM alone can provide.

## How to Use Llama 3.3 70B Function Calling via Novita AI

### Step1: Get API Key and Install it!

Entering the “Key Management“ page, you can copy the API key as indicated in the image.

### Step2: **Use Langchain to Implement the Function Calling**

We’ll create a simple math application that can perform addition and multiplication operations.

💡 While this guide uses LangChain for convenience, implementing function calling doesn’t require any specific framework. The key is in designing the right prompts to make the model understand and correctly invoke functions. LangChain is used here simply to streamline the implementation.


**Prerequisites**

First, install the required packages:

`pip install langchain-openai python-dotenv`**Setting Up the** **Environment**

Create a `.env` file in your project root and add your Novita AI API key:

`NOVITA_API_KEY=your_api_key_here`**Step 3: Implementation Steps**

**1. Define the Tools**

First, let’s create two simple mathematical tools using LangChain’s `@tool` decorator:

```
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
```
**2. Create the Tool Execution Function**

Next, implement a function to execute the tools:

```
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
```
**3. Set Up the LangChain Pipeline**

Create a chain that uses Novita AI’s LLM to select and prepare tool calls:

```
from langchain_openai import ChatOpenAI
from langchain_
… (3,420 more characters)
````

Answer:

```text
{
"useful": true,
"kind": "article",
"title": "Gemma 3 27B Function Calling",
"reason": "The text provides a specific example of a system prompt and a Python implementation using LangChain to enable function calling for a local-style model (Gemma 3)."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Gemma 3 27B Function Calling",
  "reason": "The text provides a specific example of a system prompt and a Python implementation using LangChain to enable function calling for a local-style model (Gemma 3)."
}
```

### 67. `rated[7].rate` · agent · completed · 3.9 s

- Started 2026-12-27 11:54:42, ended 2026-12-27 11:54:46

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF",
  "text": "#### iMatrix & iQuants (-i1-GGUF)\n\n Collection\n\nDedicated importance-matrix (iMatrix / IQ*) quantizations (-i1-GGUF). Pure iQuants separated from standard K-quant repos. • 164 items • Updated  •  1\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with llama.cpp:\n\ncurl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nwinget install llama.cpp # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\ngit clone https://github.com/ggml-org/llama.cpp.git cd llama.cpp cmake -B build cmake --build build -j --target llama-app # Start a local OpenAI-compatible server with a web UI: ./build/bin/llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: ./build/bin/llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\ndocker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with Ollama:\n\nollama run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with Pi:\n\n# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\n```\n# Install Pi:\nnpm install -g @earendil-works/pi-coding-agent\n# Add to ~/.pi/agent/models.json:\n{\n  \"providers\": {\n    \"llama-cpp\": {\n      \"baseUrl\": \"http://localhost:9931/v1\",\n      \"api\": \"openai-completions\",\n      \"apiKey\": \"none\",\n      \"models\": [\n        {\n          \"id\": \"ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\"\n        }\n      ]\n    }\n  }\n}\n```\n# Start Pi in your project directory: pi\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with Docker Model Runner:\n\ndocker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with Lemonade:\n\n# Download Lemonade from https://lemonade-server.ai/ lemonade pull ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nlemonade run user.Qwen3-4B-i1-GGUF-IQ4_XS\n\nlemonade list\n\nHow to use ggufvault/Qwen3-4B-i1-GGUF with Hermes Agent:\n\n# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\n# Install Hermes: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash hermes setup # Point Hermes at the local server: hermes config set model.provider custom hermes config set model.base_url http://127.0.0.1:9931/v1 hermes config set model.default ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS\n\nhermes\n\n
… (704 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 1,894 tokens in, 77 out, session `flow-collect_sources-49fe3efa/rated_7`
- Speed: prefill 734 tokens/s (2.6 s), generation 64.5 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF).

The text, exactly as scraped:

<external_data input="text">
#### iMatrix & iQuants (-i1-GGUF)

 Collection

Dedicated importance-matrix (iMatrix / IQ*) quantizations (-i1-GGUF). Pure iQuants separated from standard K-quant repos. • 164 items • Updated  •  1

How to use ggufvault/Qwen3-4B-i1-GGUF with llama.cpp:

curl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

winget install llama.cpp # Start a local OpenAI-compatible server with a web UI: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

git clone https://github.com/ggml-org/llama.cpp.git cd llama.cpp cmake -B build cmake --build build -j --target llama-app # Start a local OpenAI-compatible server with a web UI: ./build/bin/llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS # Run inference directly in the terminal: ./build/bin/llama cli -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

docker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Ollama:

ollama run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Pi:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

```
# Install Pi:
npm install -g @earendil-works/pi-coding-agent
# Add to ~/.pi/agent/models.json:
{
  "providers": {
    "llama-cpp": {
      "baseUrl": "http://localhost:9931/v1",
      "api": "openai-completions",
      "apiKey": "none",
      "models": [
        {
          "id": "ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS"
        }
      ]
    }
  }
}
```
# Start Pi in your project directory: pi

How to use ggufvault/Qwen3-4B-i1-GGUF with Docker Model Runner:

docker model run hf.co/ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

How to use ggufvault/Qwen3-4B-i1-GGUF with Lemonade:

# Download Lemonade from https://lemonade-server.ai/ lemonade pull ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

lemonade run user.Qwen3-4B-i1-GGUF-IQ4_XS

lemonade list

How to use ggufvault/Qwen3-4B-i1-GGUF with Hermes Agent:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

# Install Hermes: curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash hermes setup # Point Hermes at the local server: hermes config set model.provider custom hermes config set model.base_url http://127.0.0.1:9931/v1 hermes config set model.default ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

hermes

How to use ggufvault/Qwen3-4B-i1-GGUF with OpenClaw:

# Install llama.cpp: brew install llama.cpp # Start a local OpenAI-compatible server: llama serve -hf ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS

# Install OpenClaw: npm install -g openclaw@latest # Register the local server and set it as the default model: openclaw onboard --non-interactive --mode local \ --auth-choice custom-api-key \ --custom-base-url http://127.0.0.1:9931/v1 \ --custom-model-id "ggufvault/Qwen3-4B-i1-GGUF:IQ4_XS" \ --custom-provider-id llama-cpp \ --custom-compatibility openai \ --custom-text-input \ --accept-risk \ --skip-health

openclaw agent --local --agent main --message "Hello from Hugging Face"

4-bit
</external_data>

Answer with these fields:
- useful: true only if this is a content-rich article or paper that genuinely deals with the topic — not an abstract-only page, a landing page, or an off-topic text. A topic of several parts (A, B and C): a source that treats one part thoroughly is useful; the reason names which part.
  - What the topic excludes ("no religious pages") is not useful, however thorough.
  - A text that uses the topic's word in another sense than the topic means (a "calling" from God when the topic is about work, an appeal in court, a professorship) is `other` and not useful.
  - A dictionary entry or a list of word meanings is `other` and not useful.
- kind: one of article, paper, landing, other.
- title: the page's own title as written in the text; if there is none, a short title derived from the text.
- reason: one sentence, why it is or is not a useful source.

Judge only from the text itself; use no outside knowledge; names and titles exactly as written.
````

Answer:

```text
{
  "useful": false,
  "kind": "other",
  "title": "ggufvault/Qwen3-4B-i1-GGUF",
  "reason": "The text provides installation and configuration commands for a specific model but does not contain instructions on how to write prompts or system prompts for tool calling."
}
```

Result:

```json
{
  "useful": false,
  "kind": "other",
  "title": "ggufvault/Qwen3-4B-i1-GGUF",
  "reason": "The text provides installation and configuration commands for a specific model but does not contain instructions on how to write prompts or system prompts for tool calling."
}
```

### 68. `rated[8].rate` · agent · completed · 5.8 s

- Started 2026-12-27 11:54:46, ended 2026-12-27 11:54:52

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
  "text": "# 🌠Qwen3-Coder: How to Run Locally\n\nRun Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.\n\nQwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.\n\nWe also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.\n\n**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:\n\n## 🖥️ **Running Qwen3-Coder**\n\n### ⚙️ Recommended Settings\n\nQwen recommends these inference settings for both models:\n\n`temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`\n\n- **Temperature of 0.7**\n- Top_K of 20 \n- Min_P of 0.00 (optional, but 0.01 works well, llama.cpp default is 0.1) \n- Top_P of 0.8 \n- **Repetition Penalty of 1.05**\n- Chat template: \n- Recommended context output: 65,536 tokens (can be increased). Details here. \n\n**Chat template/prompt format with newlines un-rendered**\n\n**Chat template for tool calling** (Getting the current temperature for San Francisco). More details here for how to format tool calls.\n\n### Run Qwen3-Coder-30B-A3B-Instruct:\n\nTo achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.\n\n**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.\n\nGiven that this is a non thinking model, there is no need to set `thinking=False` and the model does not generate `<think> </think>` blocks.\n\n#### 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial\n\n- Install - `ollama`if you haven't already! You can only run models up to 32B in size.\n\n- Run the model! Note you can call - `ollama serve`in another terminal if it fails! We include all our fixes and suggested parameters (temperature etc) in- `params`in our Hugging Face upload!\n\n#### ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial\n\n- Obtain the latest - `llama.cpp`on GitHub here. You can follow the build instructions below as well. Change- `-DGGML_CUDA=ON`to- `-DGGML_CUDA=OFF`if you don't have 
… (5,392 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 3,078 tokens in, 73 out, session `flow-collect_sources-49fe3efa/rated_8`
- Speed: prefill 691 tokens/s (4.5 s), generation 60.9 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally).

The text, exactly as scraped:

<external_data input="text">
# 🌠Qwen3-Coder: How to Run Locally

Run Qwen3-Coder-30B-A3B-Instruct and 480B-A35B locally with Unsloth Dynamic quants.

Qwen3-Coder is Qwen’s new series of coding agent models, available in 30B (**Qwen3-Coder-Flash**) and 480B parameters. **Qwen3-480B-A35B-Instruct** achieves SOTA coding performance rivalling Claude Sonnet-4, GPT-4.1, and Kimi K2, with 61.8% on Aider Polygot and support for 256K (extendable to 1M) token context.

We also uploaded Qwen3-Coder with native **1M context length** extended by YaRN and full-precision 8bit and 16bit versions. Unsloth also now supports fine-tuning and RL of Qwen3-Coder.

**Qwen3 Coder - Unsloth Dynamic 2.0 GGUFs**:

## 🖥️ **Running Qwen3-Coder**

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

### Run Qwen3-Coder-30B-A3B-Instruct:

To achieve inference speeds of 6+ tokens per second for our Dynamic 4-bit quant, have at least **18GB of unified memory** (combined VRAM and RAM) or **18GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the UD_Q8_K_XL quant (full precision), which is 32.5GB, will require at least **33GB of unified memory** (VRAM + RAM) or **33GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.

Given that this is a non thinking model, there is no need to set `thinking=False` and the model does not generate `<think> </think>` blocks.

#### 🦙 Ollama: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Install - `ollama`if you haven't already! You can only run models up to 32B in size.

- Run the model! Note you can call - `ollama serve`in another terminal if it fails! We include all our fixes and suggested parameters (temperature etc) in- `params`in our Hugging Face upload!

#### ✨ Llama.cpp: Run Qwen3-Coder-30B-A3B-Instruct Tutorial

- Obtain the latest - `llama.cpp`on GitHub here. You can follow the build instructions below as well. Change- `-DGGML_CUDA=ON`to- `-DGGML_CUDA=OFF`if you don't have a GPU or just want CPU inference.- **For Apple Mac / Metal devices**, set- `-DGGML_CUDA=OFF`then continue as usual - Metal support is on by default.

- You can directly pull from HuggingFace via: 
- Download the model via (after installing - `pip install huggingface_hub hf_transfer`). You can choose UD_Q4_K_XL or other quantized versions. If downloads get stuck, see Hugging Face Hub, XET debugging

### Run Qwen3-Coder-480B-A35B-Instruct:

To achieve inference speeds of 6+ tokens per second for our 1-bit quant, we recommend at least **150GB of unified memory** (combined VRAM and RAM) or **150GB of system RAM** alone. As a rule of thumb, your available memory should match or exceed the size of the model you’re using. E.g. the Q2_K_XL quant, which is 180GB, will require at least **180GB of unified memory** (VRAM + RAM) or **180GB of RAM** for optimal performance.

**NOTE:** The model can run on less memory than its total size, but this will slow down inference. Maximum memory is only needed for the fastest speeds.

#### 📖 Llama.cpp: Run Qwen3-Coder-480B-A35B-Instruct Tutorial

For Coder-480B-A35B, we will specifically use Llama.cpp for optimized inference and a plethora of options.

- Obtain the latest - `llama.cpp`on GitHub here. You can follow the build instructions below as well. Change- `-DGGML_CUDA=ON`to- `-DGGML_CUDA=OFF`if you don't have a GPU or just want CPU inference.
- You can directly use llama.cpp to download the model but I normally suggest using - `huggingface_hub`To use llama.cpp directly, do:
- Or, download the model via (after installing - `pip install huggingface_hub hf_transfer`). You can choose UD-Q2_K_XL, or other quantized versions..
- Run the model in conversation mode and try any prompt. 
- Edit - `--threads -1`for the number of CPU threads,- `--ctx-size`262114 for context length,- `--n-gpu-layers 99`for GPU offloading on how many layers. Try adjusting it if your GPU goes out of memory. Also remove it if you have CPU only inference.

#### 🛠️ Improving generation speed

If you have more VRAM, you can try offloading more MoE layers, or offloading whole layers themselves.

Normally, `-ot ".ffn_.*_exps.=CPU"` offloads all MoE layers to the CPU! This effectively allows you to fit all non MoE layers on 1 GPU, improving generation speeds. You can customize the regex expression to fit more layers if you have more GPU capacity.

If you have a bit more GPU memory, try `-ot ".ffn_(up|down)_exps.=CPU"` This offloads up and down projection MoE layers.

Try `-ot ".ffn_(up)_exps.=CPU"` if you have even more GPU memory. This offloads only up projection MoE layers.

You can also customize the regex, for example `-ot "\.(6|7|8|9|[0-9][0-9]|[0-9][0-9][0-9])\.ffn_(gate|up|down)_exps.=CPU"` means to offload gate, up and down MoE layers but only from the 6th layer onwards.

The latest llama.cpp release also introduces high throughput mode. Use `llama-parallel`. Read more about it here. You can also **quantize the K
… (3,340 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Qwen3-Coder: How to Run Locally",
  "reason": "The text provides specific chat templates, inference settings, and fixes for tool calling using the Qwen3-Coder model via llama.cpp and Ollama."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Qwen3-Coder: How to Run Locally",
  "reason": "The text provides specific chat templates, inference settings, and fixes for tool calling using the Qwen3-Coder model via llama.cpp and Ollama."
}
```

### 69. `rated[9].rate` · agent · completed · 5.4 s

- Started 2026-12-27 11:54:52, ended 2026-12-27 11:54:57

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://github.com/jeaneigsi/finetune_tool_calling",
  "text": "Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo.\n\n```\n# Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models\n## Overview\n**Tool Dataset Weaver** is a framework for generating, validating, evaluating, and fine-tuning high-quality multi-turn tool-calling datasets.\nThe project is inspired by the **ToolWeave** methodology: instead of generating tool-calling conversations directly from prompts, the dataset is built through a structured pipeline:\n```text\nTool Registry\n→ Tool Graph\n→ User Goals\n→ Workflows\n→ Executable Plans\n→ Simulated Tool Outputs\n→ Multi-turn Dialogues\n→ Validation\n→ Baseline Evaluation\n→ Fine-tuning\n→ Post-training Evaluation\n```\nThe objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:\n\n```\nunderstand the user request\nidentify missing information\nselect the correct tool\navoid inventing IDs\nfollow tool dependencies\nask clarification when needed\nrespect confirmation rules\nrecover from tool errors\nproduce valid tool calls\n```\nThis repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.\n\nMost tool-calling datasets are generated in a naïve way:\n\n```\nUser request → tool call\n```\nThis is not enough for real agentic behavior.\n\nA model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:\n\n```\nresolve restaurant\n→ search product\n→ verify availability\n→ ask confirmation\n→ create draft order\n```\nThe main problems we want to avoid are:\n\n```\nparameter hallucination\nwrong tool order\nmissing clarification\nunsafe mutation without confirmation\ninvalid JSON\ntool calls without context\nIDs invented by the model\ndatasets that look correct but are not executable\n```\nFor example, a bad dataset may teach the model to do this:\n\n```\n{\n  \"type\": \"tool_call\",\n  \"name\": \"create_order\",\n  \"arguments\": {\n    \"items\": [\n      {\n        \"product_id\": \"prod_123\",\n        \"quantity\": 2\n      }\n    ]\n  }\n}\n```\neven if `prod_123` was never produced by a previous tool.\n\nThis repository fixes that by forcing every tool argument to have a clear provenance.\n\nThe core principle is simple:\n\nA tool-calling dataset should be compiled like a program, not improvised like a conversation.\n\n\nEvery tool call must be explainable from the current state:\n\n```\nargument source ∈ {\n  user_input,\n  session_context,\n  tool_default,\n  system_default,\n  previous_tool_output,\n  confirmation_turn\n}\n```\nIf an argument has no valid source
… (5,808 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,644 tokens in, 80 out, session `flow-collect_sources-49fe3efa/rated_9`
- Speed: prefill 690 tokens/s (3.8 s), generation 56.4 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://github.com/jeaneigsi/finetune_tool_calling).

The text, exactly as scraped:

<external_data input="text">
Voici un `README.md` complet que tu peux mettre directement à la racine de ton repo.

```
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
```
The objective is to train small language models, such as **Qwen3.5-4B**, to behave like reliable reasoning agents that can:

```
understand the user request
identify missing information
select the correct tool
avoid inventing IDs
follow tool dependencies
ask clarification when needed
respect confirmation rules
recover from tool errors
produce valid tool calls
```
This repository is not just a dataset generator. It is a full experimental stack for building a domain-specific tool-calling model.

Most tool-calling datasets are generated in a naïve way:

```
User request → tool call
```
This is not enough for real agentic behavior.

A model trained only on direct mappings may learn to call tools, but it often fails when the task requires reasoning across multiple steps:

```
resolve restaurant
→ search product
→ verify availability
→ ask confirmation
→ create draft order
```
The main problems we want to avoid are:

```
parameter hallucination
wrong tool order
missing clarification
unsafe mutation without confirmation
invalid JSON
tool calls without context
IDs invented by the model
datasets that look correct but are not executable
```
For example, a bad dataset may teach the model to do this:

```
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
```
even if `prod_123` was never produced by a previous tool.

This repository fixes that by forcing every tool argument to have a clear provenance.

The core principle is simple:

A tool-calling dataset should be compiled like a program, not improvised like a conversation.


Every tool call must be explainable from the current state:

```
argument source ∈ {
  user_input,
  session_context,
  tool_default,
  system_default,
  previous_tool_output,
  confirmation_turn
}
```
If an argument has no valid source, the example must be rejected.

This is especially important for IDs:

```
merchant_id
product_id
draft_id
user_id
order_id
```
The model must never learn to invent these values.

The main goal of this repo is to build a reliable fine-tuning pipeline for a small reasoning model specialized in tool use.

The current target model is:

```
unsloth/Qwen3.5-4B
```
The training strategy is:

```
1. Generate structured tool-calling conversations
2. Validate the dataset before training
3. Run baseline evaluation on the base model
4. Fine-tune with LoRA / QLoRA using Unsloth
5. Evaluate the fine-tuned model
6. Compare baseline vs fine-tuned performance
7. Analyze errors
8. Regenerate better data based on failures
```
The first objective is not to maximize benchmark scores. The first objective is to build a model that behaves safely and predictably in a real tool-calling environment.

This repository handles five major responsibilities.

The repo generates multi-turn conversations from structured tool workflows.

It does not generate conversations directly. It first creates intermediate representations:

```
tool registry
tool graph
workflow pattern
user goal
executable plan
simulated outputs
dialogue
```
This allows the dataset to remain auditable.

The repo validates every generated dialogue before training.

The validator checks:

```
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
```
A dialogue should not enter training if it violates the rules.

Before fine-tuning, the base model is tested on the validation or test dataset.

This answers the question:

How good is the base model before training?


The baseline evaluation measures:

```
json_validity
action_type_accuracy
tool_accuracy
required_args_accuracy
exact_args_accuracy
exact_action_accuracy
hallucinated_id_rate
confirmation_policy_accuracy
```
Without baseline evaluation, the fine-tuning result cannot be trusted.

The repo includes a training script for Qwen3.5-4B using Unsloth.

The current training strategy is:

```
bf16 LoRA when the GPU supports it
QLoRA only if memory is limited
ClearML logging for experiment tracking
baseline evaluation before training
post-training evaluation after training
```
For Qwen3.5-4B, bf16 LoRA is preferred when enough VRAM is available.

The repo supports experiment monitoring with ClearML.

ClearML is used to track:

```
training loss
eval loss
learning rate
gradient norm
training runtime
baseline metrics
post-SFT metrics
prediction files
error analysis files
model artifacts
```
The goal is not only to know whether the loss decreased. The goal is to know whether the model became better at tool reasoning.

The project follows a ToolWeave-style generation process.

The tool registry is the source of truth for all tools.

It defines:

```
tool name
description
input schema
required parameters
output schema
tool family

… (3,418 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models",
  "reason": "The text describes a structured methodology and framework for building high-quality multi-turn tool-calling datasets specifically for small reasoning models like Qwen3.5-4B."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models",
  "reason": "The text describes a structured methodology and framework for building high-quality multi-turn tool-calling datasets specifically for small reasoning models like Qwen3.5-4B."
}
```

### 70. `rated[10].rate` · agent · completed · 5.5 s

- Started 2026-12-27 11:54:57, ended 2026-12-27 11:55:03

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf",
  "text": "# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.\n\n## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation\n\nTL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.\n\n## The Problem Nobody Talks About\n\nIf you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:\n\nEvery LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.\n\n## Problem 1: Format Drift\n\nYou define a nice clean tool calling format in your system prompt. Tell the model \"call tools like this: [TOOL: name, ARGS: {...}]\". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:\n\n```\n<tool_call>\n{\"name\": \"read_file\", \"arguments\": {\"path\": \"src/main.ts\"}}\n</tool_call>        \n```\n  \n          Wait, you never told it to do that. But that's the format it was trained on (if it's a Qwen model). The training signal is stronger than your system prompt. Always.\n\n## Problem 2: Context Poisoning\n\nThis one is more insidious. As the conversation grows, the context fills up with tool calls and their results. The model starts treating these as examples of how to call tools. But here's the catch — it doesn't actually call the tool. It just outputs text that looks like a tool call and then makes up a result.\n\nWe saw this constantly with Qwen3. After ~20 turns, instead of actually calling read_file, it would output:\n\n```\nLet me read that file for you.\n<tool_call>\n{\"name\": \"read_file\", \"arguments\": {\"path\": \"src/main.ts\"}}\n</tool_call>\nThe file contains the following:\n// ... (hallucinated content) ...        \n```\n  \n          It was mimicking the entire pattern — tool call + result — as pure text. No tool was ever executed.\n\n## Problem 3: The Model Switch Nightmare\n\nNow imagine you start a convers
… (5,711 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,698 tokens in, 84 out, session `flow-collect_sources-49fe3efa/rated_10`
- Speed: prefill 687 tokens/s (3.9 s), generation 54.9 tokens/s (1.5 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf).

The text, exactly as scraped:

<external_data input="text">
# Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.

## How We Solved LLM Tool Calling Across Every Model Family — With Hot-Swappable Models Mid-Conversation

TL;DR: Every LLM is trained on a specific tool calling format. When you force a different format, it works for a while then degrades. When you switch models mid-conversation, it breaks completely. We solved this by reverse-engineering each model family's native tool calling format, storing chat history in a model-agnostic way, and re-serializing the entire history into the current model's native format on every prompt construction. The result: zero tool calling failures across model switches, and tool calling that actually gets more stable as conversations grow longer.

## The Problem Nobody Talks About

If you've built any kind of LLM agent with tool calling, you've probably hit this wall. Here's the dirty secret of tool calling that framework docs don't tell you:

Every LLM has a tool calling format baked into its weights during training. It's not a preference — it's muscle memory. And when you try to override it, things go wrong in two very specific ways.

## Problem 1: Format Drift

You define a nice clean tool calling format in your system prompt. Tell the model "call tools like this: [TOOL: name, ARGS: {...}]". It works great for the first few messages. Then around turn 10-15, the model starts slipping. Instead of your custom format, it starts outputting something like:

```
<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>        
```
  
          Wait, you never told it to do that. But that's the format it was trained on (if it's a Qwen model). The training signal is stronger than your system prompt. Always.

## Problem 2: Context Poisoning

This one is more insidious. As the conversation grows, the context fills up with tool calls and their results. The model starts treating these as examples of how to call tools. But here's the catch — it doesn't actually call the tool. It just outputs text that looks like a tool call and then makes up a result.

We saw this constantly with Qwen3. After ~20 turns, instead of actually calling read_file, it would output:

```
Let me read that file for you.
<tool_call>
{"name": "read_file", "arguments": {"path": "src/main.ts"}}
</tool_call>
The file contains the following:
// ... (hallucinated content) ...        
```
  
          It was mimicking the entire pattern — tool call + result — as pure text. No tool was ever executed.

## Problem 3: The Model Switch Nightmare

Now imagine you start a conversation with GPT, use it for 10 turns with tool calls, and then switch to Qwen. Qwen now sees a context full of Harmony-format tool calls like:

```
<|channel|>commentary to=read_file <|constrain|>json<|message|>{"target_file":"src/main.ts"}
Tool Result: {"content": "..."}        
```
  
          Qwen has no idea what <|channel|> tokens are. It was trained on <tool_call> XML. So it either:

          
      


## How We Reverse-Engineered Each Model's Native Format

Before explaining the solution, let's talk about how we figured out what each model actually wants.

## The Easy Way: Read the Chat Template

Every model on HuggingFace ships with a Jinja2 chat template (in tokenizer_config.json). This template literally spells out the exact tokens the model was trained to produce for tool calls.

For example, Kimi K2's template shows:

`<|tool_call_begin|>functions.{name}:{idx}<|tool_call_argument_begin|>{json}<|tool_call_end|>        `
  
          Nemotron's template shows:

```
<tool_call>
<function=tool_name>
<parameter=param_name>value</parameter>
</function>
</tool_call>        
```
  
          That's it. The format is right there. No guessing needed.

## The Fun Way: Let the Model Tell You

Give any model a custom tool calling format and start a long conversation. At first, it'll obey your instructions perfectly. But after enough turns, it starts reverting — slipping back into the format it was actually trained on.

          
      


It's like the model's muscle memory — you can suppress it for a while, but it always comes back.

Here's the irony: The very behavior that was causing our problems (format drift) became our discovery tool. The model breaking our custom format was it telling us the right format to use.

And the good news: there are only ~10 model families that matter. Most models are fine-tunes of a base family (Qwen, LLaMA, Mistral, etc.) and share the same tool calling format.

## The Key Insight: Stop Fighting, Start Adapting

Instead of forcing every model into one format, we did the opposite:

          
      


This means when a user switches from GPT to Qwen mid-conversation, every historical tool call in the context gets re-written from Harmony format to Qwen's <tool_call> XML format. Qwen sees a context full of tool calls in the format it was trained on. It doesn't know a different model was used before. It just sees familiar patterns and follows them.

## The Architecture

Here's the three-layer design:

```
┌─────────────────────────────────────────────────┐
│                 Chat Storage                     │
│  Model-agnostic canonical format                │
│  {tool: "read_file", args: {...}, result: {...}} │
└──────────────────────┬──────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────┐
│              Prompt Builder                      │
│  get_parser_for_request(family) → FamilyParser  │
│  FamilyParser.serialize_tool_call(..
… (3,463 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
  "reason": "The text explains how to handle tool calling for local models like Qwen by using their native formats rather than forcing custom prompts, which prevents format drift and context poisoning."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
  "reason": "The text explains how to handle tool calling for local models like Qwen by using their native formats rather than forcing custom prompts, which prevents format drift and context poisoning."
}
```

### 71. `rated[11].rate` · agent · completed · 5.4 s

- Started 2026-12-27 11:55:03, ended 2026-12-27 11:55:08

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://ollama.com/blog/streaming-tool",
  "text": "# Streaming responses with tool calling\n\n## May 28, 2025\n\nOllama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.\n\n**Models that support using tools:**\n\n#### Example of simple tool calling (weather)\n\n#### Example of web search\n\n### Get started\n\nDownload the latest version of Ollama\n\n### cURL\n\nAn example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*\n\n```\ncurl http://localhost:11434/api/chat -d '{\n  \"model\": \"qwen3\",\n  \"messages\": [\n    {\n      \"role\": \"user\",\n      \"content\": \"What is the weather today in Toronto?\"\n    }\n  ],\n  \"stream\": true,\n  \"tools\": [\n    {\n      \"type\": \"function\",\n      \"function\": {\n        \"name\": \"get_current_weather\",\n        \"description\": \"Get the current weather for a location\",\n        \"parameters\": {\n          \"type\": \"object\",\n          \"properties\": {\n            \"location\": {\n              \"type\": \"string\",\n              \"description\": \"The location to get the weather for, e.g. San Francisco, CA\"\n            },\n            \"format\": {\n              \"type\": \"string\",\n              \"description\": \"The format to return the weather in, e.g. 'celsius' or 'fahrenheit'\",\n              \"enum\": [\"celsius\", \"fahrenheit\"]\n            }\n          },\n          \"required\": [\"location\", \"format\"]\n        }\n      }\n    }\n  ]\n}'\n```\n#### Output\n\n```\n...\n{\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:57.641643Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"celsius\"\n  },\n  \"done\": false\n}\n {\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:57.673559Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"</think>\"\n  },\n  \"done\": false\n}\n{\n  \"model\": \"qwen3\",\n  \"created_at\": \"2025-05-27T22:54:58.100509Z\",\n  \"message\": {\n    \"role\": \"assistant\",\n    \"content\": \"\",\n    \"tool_calls\": [\n      {\n        \"function\": {\n          \"name\": \"get_current_weather\",\n          \"arguments\": {\n            \"format\": \"celsius\",\n            \"location\": \"Toronto\"\n          }\n        }\n      }\n    ]\n  },\n  \"done\": false\n}\n...\n```\n### Python\n\nInstall the latest version of the Ollama Python library:\n\n```\npip install -U ollama\n```\nAn example of Ollama using a mathematical function:\n\n```\n# Define the python function\ndef add_two_numbers(a: int, b: int) -> int:\n  \"\"\"\n  Add two numbers\n  Args:\n    a (set): The first number as an int\n    b (set): The second number as an int\n  Ret
… (5,629 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,804 tokens in, 64 out, session `flow-collect_sources-49fe3efa/rated_11`
- Speed: prefill 689 tokens/s (4.1 s), generation 53.3 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://ollama.com/blog/streaming-tool).

The text, exactly as scraped:

<external_data input="text">
# Streaming responses with tool calling

## May 28, 2025

Ollama now supports streaming responses with tool calling. This enables all chat applications to stream content and also call tools in real time.

**Models that support using tools:**

#### Example of simple tool calling (weather)

#### Example of web search

### Get started

Download the latest version of Ollama

### cURL

An example of Ollama using the weather tool to answer the prompt *What is the weather today in Toronto?*

```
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
```
#### Output

```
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
```
### Python

Install the latest version of the Ollama Python library:

```
pip install -U ollama
```
An example of Ollama using a mathematical function:

```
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
```
#### Output

```
<think>
Okay, the user is asking ...
</think>
[ToolCall(function=Function(name='add_two_numbers', arguments={'a': 3, 'b': 1}))]
```
### JavaScript

Install the latest version of the Ollama JavaScript library:

```
npm i ollama
```
An example of Ollama using a mathematical function:

```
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
		        // Print content from model
            process.stdout.write(chunk.message.content);
        }
    }
}
run('qwen3').catch(console.error);
```
#### Output:

```
Question: What is 2 plus 3?
<think>
Okay, the user is asking...
</think>
Tool call: {
  function: {
    name: "addTwoNumbers",
    arguments: {
      a: 2,
      b: 3,
    },
  },
}
```
### How tool parsing works in Ollama

#### Background

We’ve built a new parser that focuses on understanding the structure of a tool call rather than simply looking for JSON.

Previously, when tools were passed into the model, the system had to wait until the entire output was generated and then parse it as JSON to determine whether it contained a tool call or normal content. Users had to wait for the *complete* generation before seeing any streamed token. This approach was reliable against malformed output, but blocked streaming because a tool call might occur at any point in the text.

Ollama supports a wide range of models, some trained with tool-specific tokens and some without. The parsing logic would needs to stream user content while being able to detect, suppress, and parse the tool call tokens.

#### Incremental Parser

The new parser directly references each model’s template to understand the prefix of the tool call. This is necessary for Ollama to underst
… (3,236 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Streaming responses with tool calling",
  "reason": "The text explains how Ollama handles tool calling, provides code examples for tool schemas, and discusses the underlying parsing logic for local models."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Streaming responses with tool calling",
  "reason": "The text explains how Ollama handles tool calling, provides code examples for tool schemas, and discusses the underlying parsing logic for local models."
}
```

### 72. `rated[12].rate` · agent · completed · 5.6 s

- Started 2026-12-27 11:55:08, ended 2026-12-27 11:55:14

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python",
  "text": "# Qwen Function Calling in Python: Examples\n\nQwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.\n\nBy OceanToken Team\n\n\nEditor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model \"can't do tools\" and pay for a bigger one.\n\n**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: \"tool\"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice=\"required\"`: Alibaba says Qwen models don't support it.\n\n## What Alibaba documents for Qwen tool calling\n\nEach tool is `{\"type\": \"function\", \"function\": {\"name\", \"description\", \"parameters\"}}`, with `parameters` written as JSON Schema. Alibaba's Model Studio function calling guide  lists the controls, and one of them behaves differently from what OpenAI users expect.\n\n| Setting | Behavior on Qwen | \n|---|---|\n| `tool_choice=\"auto\"` | Default; the model decides whether to call a tool | \n| `tool_choice={\"type\": \"function\", \"function\": {\"name\": \"x\"}}` | Forces one named tool | \n| `tool_choice=\"none\"` | No tool calls | \n| `tool_choice=\"required\"` | Not supported on Qwen models | \n| `parallel_tool_calls` | Defaults to `true`;`false`returns one call at a time | \n\nTwo practices from the same page show up directly in code. First, say in the system message when each tool should be used; Alibaba notes this usually improves tool-calling accuracy. Second, remove `tool_choice` on the request where the model summarizes tool output. If you leave a forcing value in place, the API may keep returning tool calls instead of an answer, and your loop never ends.\n\n## A complete Qwen function calling loop in Python\n\nThis script answers \"where are my orders?\" with a fake lookup. Swap in your own function and the structure stays the same.\n\n```\nimport json, os\nfrom openai import OpenAI\nclient = OpenAI(base_url=\"https://api.oceantoken.ai/v1\",\n                api_key=os.environ[\"OCEANTOKEN_API_KEY\"])\nMODEL = \"qwen/qwen3.8-max-0902\"\ndef get_order_status(order_id: str) -> dict:\n    db = {\"A100\": \"shipped\", \"A101\": \"processing\"}\n    return {\"order_id\": order_id, \"status\": db.get(order_id, \"not found\")}\nTOOLS = [{\"type\":
… (5,647 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,741 tokens in, 70 out, session `flow-collect_sources-49fe3efa/rated_12`
- Speed: prefill 698 tokens/s (3.9 s), generation 56.2 tokens/s (1.2 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python).

The text, exactly as scraped:

<external_data input="text">
# Qwen Function Calling in Python: Examples

Qwen function calling in Python with the OpenAI SDK: a complete tool loop, tool_choice values Qwen rejects, parallel calls, streaming arguments and fixes.

By OceanToken Team


Editor's note:When Qwen tool calling misbehaves, the model is rarely the first thing to blame. In our view most failures we hear about are integration mistakes: a vague tool description, a`tool_choice`value Qwen doesn't accept, a loop with no exit. Those are cheap to fix, so fix them before you conclude a model "can't do tools" and pay for a bigger one.

**Short answer:** Qwen function calling in Python uses the standard OpenAI `tools` parameter. Define each tool as a JSON Schema function, run every entry in `tool_calls`, append each result as a `role: "tool"` message with its `tool_call_id`, then call the model again. Cap the loop, and never send `tool_choice="required"`: Alibaba says Qwen models don't support it.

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

## A complete Qwen function calling loop in Python

This script answers "where are my orders?" with a fake lookup. Swap in your own function and the structure stays the same.

```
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
            result = REGISTRY[call.function.name](**args)
        except Exception as e:              # errors go back to the model as data
            result = {"error": str(e)}
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": json.dumps(result)})
```
A good run asks for both lookups in one response, because `parallel_tool_calls` is on by default, and the inner loop handles that by iterating every entry. Dependent steps, such as finding a customer and then their orders, take extra turns, which is why the cap exists. Notice that the summary call here sends no `tool_choice` at all, which is exactly what Alibaba recommends.

## Forcing a tool: why "required" fails quietly

If you come from OpenAI, `tool_choice="required"` is the obvious way to make sure a lookup happens. On Qwen, Alibaba says it isn't supported. The safer pattern is the named form, `{"type": "function", "function": {"name": "get_order_status"}}`, on the first turn only, then nothing on later turns.

There is a gateway wrinkle too. OceanToken's tool calling guide  documents `"required"` as a general option, and our text guide  says a parameter the model does not support is dropped and the request runs without it. Put those together and a forced choice may neither work nor raise an error. The model is then free to answer without calling the tool, which looks like a prompt problem and can cost a day of prompt tweaking. Log whether `tool_calls` was present on every forced turn, and alert when it isn't.

The same guide warns that a model without tool calling ignores `tools` and answers in text, again without an error. Both Qwen ids on /qwen-api list tool calling, so this bites mainly when someone swaps the model string to an id that doesn't.

## Streaming tool calls without broken JSON

With `stream=True`, calls arrive in pieces under `choices[0].delta.tool_calls`. Both Alibaba and OceanToken describe the same shape: the first piece of each call carries its `index`, `id` and function name, and later pieces append fragments to `arguments`. Join t
… (3,444 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Qwen Function Calling in Python: Examples",
  "reason": "The article provides specific instructions on prompt engineering for Qwen tool calling, such as including usage instructions in the system message and crafting mutually exclusive tool descriptions."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Qwen Function Calling in Python: Examples",
  "reason": "The article provides specific instructions on prompt engineering for Qwen tool calling, such as including usage instructions in the system message and crafting mutually exclusive tool descriptions."
}
```

### 73. `rated[13].rate` · agent · completed · 5.8 s

- Started 2026-12-27 11:55:14, ended 2026-12-27 11:55:20

Inputs:

`````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api",
  "text": "# Qwen3.7 Max API\n\nSend `Qwen/Qwen3.7-Max` to `/v1/chat/completions` for **1M-token context**, vision inputs, reasoning, and agentic tool calling.\n\n`Qwen/Qwen3.7-Max````\ncurl https://enterprise-api.oneinfer.ai/v1/ula/chat/completions \\\n  -H \"Authorization: Bearer $ONEINFER_API_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n  \"model\": \"Qwen/Qwen3.7-Max\",\n  \"messages\": [\n    {\n      \"role\": \"user\",\n      \"content\": \"Summarise the attached incident report in three bullet points.\"\n    }\n  ],\n  \"reasoning_effort\": \"medium\",\n  \"max_tokens\": 16000\n}'\n```\n- max_tokens covers reasoning and the visible answer together, so a low cap can end a reply before any text appears.\n\nResponse fields (OpenAI chat completions shape)\n\n- `choices[0].message.content`\n- the answer text\n- `choices[0].message.tool_calls`\n- function calls, when tools are sent\n- `choices[0].finish_reason`\n- stop, length or tool_calls\n- `usage.prompt_tokens`\n- input tokens billed\n- `usage.completion_tokens`\n- output tokens billed, reasoning included\n\n## Exact model ID and flagship agentic capabilities\n\nPass model: \"Qwen/Qwen3.7-Max\" to https://api.oneinfer.ai/v1/chat/completions. No separate key is needed (is_byok is false).\n\nThe live catalog lists text and image inputs, text output, a 1M-token context window, and tool calling enabled (is_tool_calling_enabled: true).\n\nQwen/Qwen3.7-Max\n\nAlibaba’s flagship Qwen 3.7 model for frontier reasoning, coding, and 1M-context agentic workflows.\n\nCatalog record (get-all-models, 8 Dec 2026)\n\n```\n{\n  \"model_name\": \"Qwen/Qwen3.7-Max\",\n  \"input_modalities\": [\"text\", \"image\"],\n  \"output_modalities\": [\"text\"],\n  \"model_context_length\": \"1M\",\n  \"is_tool_calling_enabled\": true\n}\n```\n### 1M-token window\n\nFits entire repositories or multi-hundred-page specs in one request.\n\n### Agentic tool calling\n\nDesigned for multi-step coding and reasoning tool chains.\n\n1M-context coding & tool-calling request\n\n```\ncurl https://api.oneinfer.ai/v1/chat/completions \\\n  -H \"Authorization: Bearer $ONEINFER_API_KEY\" \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"model\": \"Qwen/Qwen3.7-Max\",\n    \"messages\": [{\"role\": \"user\", \"content\": \"Trace the race condition across these service files and propose a patch.\"}],\n    \"max_tokens\": 8192\n  }'\n```\n## Parameter reference and 1M-context prompt layout\n\nFor 1M-context coding agents, place unchanging repository files and tool schemas in the earliest messages so requests hit the $0.55/1M cached input rate on follow-up turns. Set max_tokens to 8,192 or higher and enable stream: true for long architectural responses.\n\nBe
… (5,584 more characters)
`````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 3,001 tokens in, 72 out, session `flow-collect_sources-49fe3efa/rated_13`
- Speed: prefill 692 tokens/s (4.3 s), generation 52.5 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api).

The text, exactly as scraped:

<external_data input="text">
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
```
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

```
{
  "model_name": "Qwen/Qwen3.7-Max",
  "input_modalities": ["text", "image"],
  "output_modalities": ["text"],
  "model_context_length": "1M",
  "is_tool_calling_enabled": true
}
```
### 1M-token window

Fits entire repositories or multi-hundred-page specs in one request.

### Agentic tool calling

Designed for multi-step coding and reasoning tool chains.

1M-context coding & tool-calling request

```
curl https://api.oneinfer.ai/v1/chat/completions \
  -H "Authorization: Bearer $ONEINFER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen3.7-Max",
    "messages": [{"role": "user", "content": "Trace the race condition across these service files and propose a patch."}],
    "max_tokens": 8192
  }'
```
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

When running Qwen/Qwen3.7-Max across 300K to 950K tokens, structure your request so unchanging repository files, architecture docs, and tool definitions appear first in messages[], followed by the dynamic task prompt or failing CI log. That layout triggers the 80% cache-read discount ($0.55/1M) on subsequent turns.

Always set HTTP client read timeouts to 120–180 seconds for large prefills, enable stream: true with stream_options: {"include_usage": true}, and allocate max_tokens at 8,192 or higher so default reasoning never truncates final tool calls or patches.

## Error recovery and retry discipline on 1M-context Qwen3.7 Max calls

On 500K-to-950K-token requests, guard against HTTP 400 context overflows by reserving at least 16,384 tokens for max_tokens inside the 1,000,000-token cap, and implement jittered exponential backoff for 429 rate-limit responses.

## Production checklist for Qwen3.7 Max 1M-context agents

Keep repository context static in messages[0] for $0.55/1M caching, set 120s+ read timeouts on 500K+ prompts, and a
… (3,414 more characters)
`````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Qwen3.7 Max API",
  "reason": "The text provides specific instructions on prompt layout, tool schema strictness, and parameter settings for building agentic workflows with the Qwen3.7-Max model."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Qwen3.7 Max API",
  "reason": "The text provides specific instructions on prompt layout, tool schema strictness, and parameter settings for building agentic workflows with the Qwen3.7-Max model."
}
```

### 74. `rated[14].rate` · agent · completed · 5.3 s

- Started 2026-12-27 11:55:20, ended 2026-12-27 11:55:25

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf",
  "text": "## This tutorial uses\n\nQwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.\n\n- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.\n- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model=\"Qwen/Qwen3.5-35B-A3B\") messages = [ {\"role\": \"system\", \"content\": \"You are a concise technical assistant.\"}, {\"role\": \"user\", \"content\": \"Explain how Mixture-of-Experts routing works in one paragraph.\"} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue your request.- **Pro tip:**The 3B active parameter count means inference is fast, but the MoE router still processes all 35B weights for routing. Expect ~2-4s per response on the hosted API. For batch workloads, use the `InferenceEndpoint` class for a dedicated instance.\n- ## Step 3: Send Multimodal Prompts with Images and Video- Qwen3.5-35B-A3B accepts images and video frames directly in the chat message structure. Use the - `content`field as a list of typed parts:- `from huggingface_hub import InferenceClient client = InferenceClient(model=\"Qwen/
… (4,115 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,483 tokens in, 92 out, session `flow-collect_sources-49fe3efa/rated_14`
- Speed: prefill 686 tokens/s (3.6 s), generation 59.2 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf).

The text, exactly as scraped:

<external_data input="text">
## This tutorial uses

Qwen3.5-35B-A3B is an open-source model on Hugging Face supporting vision, text, tool calling, and reasoning.

- ## Step 1: Understand the Architecture and Set Up Your Environment- Qwen3.5-35B-A3B uses a Mixture-of-Experts (MoE) design: 35B total parameters but only ~3B active per token, giving near-3B inference speed with 35B-level quality. It supports text, image, and video inputs plus structured tool calling. - Install the required packages: - `pip install transformers huggingface_hub pillow`- Authenticate with Hugging Face (required for gated or large models): - `pip install -U huggingface_hub huggingface-cli login`- Enter your HF token when prompted. Verify the model card at - `https://huggingface.co/Qwen/Qwen3.5-35B-A3B`to confirm access. If you plan local inference, you'll need ~70 GB VRAM for full precision or ~20 GB with 4-bit quantization via- `bitsandbytes`.- For most users, the Hugging Face Inference API is the fastest path—no GPU required. - **Pro tip:**If you only need text generation, you can skip image/video libraries. Install `pillow` and `torchvision` only when you plan multimodal inputs to keep your environment lean.
- ## Step 2: Run Your First Text Chat via the Hugging Face API- The quickest way to interact with Qwen3.5-35B-A3B is through the - `huggingface_hub`Inference API. No local GPU needed.- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") messages = [ {"role": "system", "content": "You are a concise technical assistant."}, {"role": "user", "content": "Explain how Mixture-of-Experts routing works in one paragraph."} ] response = client.chat_completion( messages=messages, max_tokens=512, temperature=0.7, top_p=0.9 ) print(response.choices[0].message.content)`- The - `chat_completion`method uses the model's built-in chat template automatically. For streaming responses, add- `stream=True`and iterate over chunks. Adjust- `max_tokens`based on your task—shorter limits reduce latency on the MoE router.- If you hit rate limits, add - `wait_for_model=True`to queue your request.- **Pro tip:**The 3B active parameter count means inference is fast, but the MoE router still processes all 35B weights for routing. Expect ~2-4s per response on the hosted API. For batch workloads, use the `InferenceEndpoint` class for a dedicated instance.
- ## Step 3: Send Multimodal Prompts with Images and Video- Qwen3.5-35B-A3B accepts images and video frames directly in the chat message structure. Use the - `content`field as a list of typed parts:- `from huggingface_hub import InferenceClient client = InferenceClient(model="Qwen/Qwen3.5-35B-A3B") # Image input messages = [ {"role": "user", "content": [ {"type": "image_url", "image_url": {"url": "https://example.com/chart.png"}}, {"type": "text", "text": "Describe the trend in this chart and identify the inflection point."} ]} ] response = client.chat_completion(messages=messages, max_tokens=1024) print(response.choices[0].message.content) # Video input (pass frames or a video URL) video_messages = [ {"role": "user", "content": [ {"type": "video", "video": {"url": "https://example.com/clip.mp4"}}, {"type": "text", "text": "Summarize the key actions in this 10-second clip."} ]} ]`- For local images, base64-encode them: - `data:image/png;base64,{b64_string}`. Video is typically sampled at 1-2 fps by the processor. Keep images under 10 MB and videos under 30 seconds for reliable API responses.- **Pro tip:**When sending local files, resize images to max 1344x1344 pixels before encoding. Oversized images cause the vision encoder to pad heavily, increasing token count and latency without improving accuracy.
- ## Step 4: Leverage Structured Tool/Function Calling- Qwen3.5-35B-A3B defines tool calls using XML-style tags in its chat template. You can trigger them by declaring available tools in the system prompt: - `system_prompt = """You can call the following tools: <tools> <function name="get_weather"> <parameter name="city" type="string" description="City name" /> <parameter name="units" type="string" description="celsius or fahrenheit" /> </function> <function name="search_web"> <parameter name="query" type="string" description="Search query" /> </function> </tools> When you need a tool, respond with: <tool_call> <function name="get_weather"> <parameter name="city">Tokyo</parameter> <parameter name="units">celsius</parameter> </function> </tool_call>""" messages = [ {"role": "system", "content": system_prompt}, {"role": "user", "content": "What's the weather in Tokyo right now?"} ] response = client.chat_completion(messages=messages, max_tokens=256) print(response.choices[0].message.content) # Output: <tool_call><function name="get_weather">...</function></tool_call>`- Parse the XML with - `xml.etree.ElementTree`or a regex to extract function names and parameters, execute your backend logic, then feed the result back as a new message.- **Pro tip:**Always include a fallback instruction in the system prompt: 'If no tool is needed, respond directly.' Without it, the model may emit empty tool_call tags. Validate parsed parameters against your schema before execution to prevent injection.
- ## Step 5: Optimize for Production: Quantization, Caching, and Batch Inference- For local deployment, load the model with 4-bit quantization to fit in ~20 GB VRAM: - `from transformers import AutoModelForCausalLM, AutoTokenizer import torch model_id = "Qwen/Qwen3.5-35B-A3B" tokenizer = AutoTokenizer.from_pretrained(model_id) model = AutoModelForCausalLM.from_pretrained( model_id, torch_dtype=t
… (2,051 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Getting Started with Qwen3.5-35B-A3B Multimodal Reasoning with Efficient MoE Inference",
  "reason": "The text provides specific instructions on how to write system prompts for tool calling using XML-style tags with the Qwen3.5-35B-A3B model."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Getting Started with Qwen3.5-35B-A3B Multimodal Reasoning with Efficient MoE Inference",
  "reason": "The text provides specific instructions on how to write system prompts for tool calling using XML-style tags with the Qwen3.5-35B-A3B model."
}
```

### 75. `rated[15].rate` · agent · completed · 5.4 s

- Started 2026-12-27 11:55:25, ended 2026-12-27 11:55:31

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://docs.mistral.ai/inference/conversations/function-calling",
  "text": "- Models and inference\n- Conversations\n- Function Calling \n\n# Function Calling\n\nFunction calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.\n\nBefore continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.\n\n## Before You Start\n\n### Available Models\n\nCurrently, among the function calling capable models, we have the following non-exhaustive list:\n\n| General Models | Specialized Models | Reasoning Models | \n|---|---|---|\n| Mistral Large 4 - mistral-large-latest | Devstral 2.0 - devstral-latest | Magistral Medium 1.2 - magistral-medium-latest | \n| Mistral Medium 3.5 - mistral-medium-latest | Devstral Small 2 - devstral-small-latest | Magistral Small 1.2 - magistral-small-latest | \n| Mistral Small 4 - mistral-small-latest | Voxtral Small - voxtral-small-latest | |\n| Mistral Small Creative - labs-mistral-small-creative | Codestral - codestral-latest | |\n| Ministral 3 14B - ministral-14b-latest | ||\n| Ministral 3 8B - ministral-8b-latest | ||\n| Ministral 3 3B - ministral-3b-latest | \n\nFor more exhaustive information about all our models, visit the Models Page.\n\n## Five Steps\n\nAt a glance, there are five main steps with function calling:\n\n- **1. Developer:**Specify Functions/Tools, and a System Prompt (optional)\n- **2. User:**Query the Model powered with the new Functions/Tools\n- **3. Model:**Generates function arguments if applicable when necessary\n- **4. Developer:**Executes the corresponding function to obtain tool results\n- **5. Model:**Generates an answer based on the tool results\n\nIn general, a chat with function calling will always look like the following:\n\n| Sequence Type | Role Flow | \n|---|---|\n| No Function Call | system* →user→assistant→user→ ... | \n| Function Calling | system* →user→assistantfunction call 1 →toolresult 1 →assistant→ user → ... | \n| Successive Function Calling | system* →user→assistantfc.1 →toolr.1 →assistantfc.2 →toolr.2→assistant→user→ ... | \n| Parallel Function Calling | system* →user→assistantfc.1, fc.2 →toolr.1 →toolr.2 →assistant→user→ ... | \n| *optional | \n\nIn this guide, we will walk through a **simple function calling example** to demonstrate how function calling works with Mistral models in these five steps.\n\n
… (5,622 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,700 tokens in, 68 out, session `flow-collect_sources-49fe3efa/rated_15`
- Speed: prefill 689 tokens/s (3.9 s), generation 50.0 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://docs.mistral.ai/inference/conversations/function-calling).

The text, exactly as scraped:

<external_data input="text">
- Models and inference
- Conversations
- Function Calling 

# Function Calling

Function calling, under the Tool Calling umbrella, allows Mistral models to connect to external local tools. By integrating Mistral models with external tools such as user defined functions or APIs, users can build applications catering to specific use cases and practical problems. In this guide, for instance, we wrote two functions for tracking payment status and payment date. We can use these two tools to provide answers for payment-related queries.

Before continuing, we recommend reading the Chat Completions documentation to learn more about the chat completions API and how to use it before proceeding.

## Before You Start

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

```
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
```
### Step 1. Developer

### Functions and System Definitions

Developers can define all the necessary tools for their use cases. Often, we might have multiple tools at our disposal. For this example, let's consider we have two functions as our two tools:

- retrieve_payment_status: To retrieve payment status given a transaction ID.
- retrieve_payment_date: To retrieve payment date given a transaction ID.

```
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
```
For ease of use, we will organize the two functions into a dictionary where keys represent the function names, and values are the functions themselves.
**This allows us to dynamically call each function based on its function name.**

```
names_to_functions = {
    'retrieve_payment_status': retrieve_payment_status,
    'retrieve_payment_date': retrieve_payment_date,
}
```
When setting up a model capable of function calling and agentic workflows, it is **recommended to provide context and custom instructions** under the system role umbrella. You can do this by adding a system message to the chat history.
For this example, we will define a very simple system prompt to guide the model on how to use the provided tools.

```
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. You can use the following tools to help answer the user's questions related to payment transactions."
    }
]
```
In order for models to understand these functions, we need to outline the **function specifications with a JSON schema**. Specifically, we need to describe the type, function name, function description, function parameters, and the
… (3,432 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Function Calling",
  "reason": "The text provides specific instructions and code examples for defining system prompts, tool specifications using JSON schemas, and the five-step workflow for implementing function calling and agentic workflows."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Function Calling",
  "reason": "The text provides specific instructions and code examples for defining system prompts, tool specifications using JSON schemas, and the five-step workflow for implementing function calling and agentic workflows."
}
```

### 76. `rated[16].rate` · agent · completed · 6.0 s

- Started 2026-12-27 11:55:31, ended 2026-12-27 11:55:37

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
  "text": "### Run this model with HF Jobs\n\nRun `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.\n\nPaste one of these prompts into your coding agent:\n\n#### Fine-tune on my dataset\n\nUse HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.\n\n#### Run batch inference\n\nUse HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.\n\n#### Evaluate on a benchmark\n\nUse HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.\n\n#### Quantize for lower memory use\n\nUse HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.\n\n### Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.\n\n- Libraries\n-  Transformers How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline(\"text-generation\", model=\"Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2\") messages = [ {\"role\": \"user\", \"content\": \"Who are you?\"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained(\"Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2\") model = AutoModelForCausalLM.from_pretrained(\"Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2\", device_map=\"auto\") messages = [ {\"role\": \"user\", \"content\": \"Who are you?\"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors=\"pt\", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs[\"input_ids\"].shape[-1]:]))`\n- Notebooks\n- Google Colab\
… (5,555 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 3,180 tokens in, 84 out, session `flow-collect_sources-49fe3efa/rated_16`
- Speed: prefill 691 tokens/s (4.6 s), generation 63.8 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2).

The text, exactly as scraped:

<external_data input="text">
### Run this model with HF Jobs

Run `Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2` on Hugging Face's managed compute, monitor its progress, and retrieve the results when it's done.

Paste one of these prompts into your coding agent:

#### Fine-tune on my dataset

Use HF Jobs and TRL to fine-tune https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which dataset to train on, then push the fine-tuned model to a new private model repo. Run `hf jobs --help` first to learn the CLI.

#### Run batch inference

Use HF Jobs to run batch inference with https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 on the inputs in a mounted HF Bucket. Ask me which Bucket to use, then write the outputs back to it and keep each input ID. Run `hf jobs --help` first to learn the CLI.

#### Evaluate on a benchmark

Use HF Jobs to evaluate https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Ask me which benchmark to run, then save the scores and the per-example results to a new private dataset repo. Run `hf jobs --help` first to learn the CLI.

#### Quantize for lower memory use

Use HF Jobs to create a 4-bit version of https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2. Push it to a new private model repo, then reload it from there and report its memory footprint. Run `hf jobs --help` first to learn the CLI.

### Instructions to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
-  Transformers How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with Transformers: `# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") messages = [ {"role": "user", "content": "Who are you?"}, ] pipe(messages)``# pip install -U transformers accelerate # Load model directly from transformers import AutoTokenizer, AutoModelForCausalLM tokenizer = AutoTokenizer.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2") model = AutoModelForCausalLM.from_pretrained("Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", device_map="auto") messages = [ {"role": "user", "content": "Who are you?"}, ] inputs = tokenizer.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=256) print(tokenizer.decode(outputs[0][inputs["input_ids"].shape[-1]:]))`
- Notebooks
- Google Colab
- Kaggle
- Local Apps Settings
-  llama.cpp  How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with llama.cpp: ##### Install (macOS, Linux)curl -LsSf https://llama.app/install.sh | sh # Start a local OpenAI-compatible server with a web UI: llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Install from WinGet (Windows)winget install llama.cpp # Start a local OpenAI-compatible server with a web UI: llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Build from source codegit clone https://github.com/ggml-org/llama.cpp.git cd llama.cpp cmake -B build cmake --build build -j --target llama-app # Start a local OpenAI-compatible server with a web UI: ./build/bin/llama serve -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 # Run inference directly in the terminal: ./build/bin/llama cli -hf Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 ##### Use Dockerdocker model run hf.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 
- Llama new
- LM Studio
- Jan
-  vLLM  How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with vLLM: ##### Install from pip and serve model`# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Dockerdocker model run hf.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 
-  SGLang  How to use Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 with SGLang: ##### Install from pip and serve model`# Install SGLang from pip: pip install sglang # Start the SGLang server: python3 -m sglang.launch_server \ --model-path "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'`##### Use Docker images`docker run --gpus all \ --shm-size 32g \ -p 30000:30000 \ -v ~/.cache/huggingface:/root/.cache/huggingface \ --env "HF_TOKEN=<secret>" \ --ipc=host \ lmsysorg/sglang:latest \ python3 -m sglang.launch_server \ --model-path "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/comp
… (3,442 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
  "reason": "The text explains specific improvements for function calling in Mistral models, such as moving function descriptions outside of the system prompt and shortening the required syntax."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
  "reason": "The text explains specific improvements for function calling in Mistral models, such as moving function descriptions outside of the system prompt and shortening the required syntax."
}
```

### 77. `rated[17].rate` · agent · completed · 3.5 s

- Started 2026-12-27 11:55:37, ended 2026-12-27 11:55:40

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://ollama.com/calebfahlgren/natural-functions",
  "text": "5,917 Downloads Updated 2 years ago\n\nollama run calebfahlgren/natural-functions\n\nName\n\n7 models\n\nnatural-functions:latest\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:pizza\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q4_0\n\n4.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q4_K_M\n\n4.4GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q5_K_M\n\n5.1GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q6_K\n\n5.9GB · 32K context window · Text · 2 years ago\n\nnatural-functions:Q8_0\n\n7.7GB · 32K context window · Text · 2 years ago\n\n**HuggingFace**\n**HuggingFace GGUF**\n**Demo Notebook**\n\n```\nollama run calebfahlgren/natural-functions:pizza\n```\n```\n>>> what is your job?\nI am an AI-powered personal assistant. My primary function is to assist you with various tasks, such as ordering a pizza with custom toppings\n>>> what is quantization?\nQuantization is the process of approximating a set of data with a smaller set. In machine learning, quantization is often used to reduce the memory requirements and computational complexity of deep neural \nnetworks by mapping floating-point numbers to integer representations\n>>> can you order me a pizza?\nOf course! I can help you order a pizza with custom toppings. Could you please provide me with the size, type of crust, list of toppings, and the delivery address?\n>>> order me a large pepperoni, thin crust and send it to 12345 E Texas, Dallas TX\n<functioncall> {\"name\": \"order_pizza\", \"arguments\": '{\"size\": \"large\", \"crust\": \"thin\", \"toppings\": [\"pepperoni\"], \"delivery_address\": \"12345 E Texas, Dallas TX\"}'}\n>>> {\"pizza_order\": {\"estimated_delivery\": \"12:30pm\", \"status\": \"success\"}\nYour pizza has been successfully ordered and is expected to be delivered by 12:30pm\n```\nYou can set the system prompt with `/set system` with your function definitions.\n\n```\n>>> /set system \"\"\"\n... You are a helpful assistant with access to the following functions. Use them if required - \n... {\n...     \"name\": \"order_pizza\",\n...     \"description\": \"Order a pizza with custom toppings\",\n...     \"parameters\": {\n...         \"type\": \"object\",\n...         \"properties\": {\n...             \"size\": {\n...                 \"type\": \"string\",\n...                 \"description\": \"Size of the pizza (small, medium, large)\"\n...             },\n...             \"crust\": {\n...                 \"type\": \"string\",\n...                 \"description\": \"Type of crust (thin, regular, thick)\"\n...             },\n...             \"toppings\": {\n...                 \"type\": \"array\",\n...  
… (1,287 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 1,687 tokens in, 63 out, session `flow-collect_sources-49fe3efa/rated_17`
- Speed: prefill 737 tokens/s (2.3 s), generation 58.9 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://ollama.com/calebfahlgren/natural-functions).

The text, exactly as scraped:

<external_data input="text">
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

```
ollama run calebfahlgren/natural-functions:pizza
```
```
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
```
You can set the system prompt with `/set system` with your function definitions.

```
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
```
```
>>> can you send a small cheese pizza to 444566 Oregon Ave, Nashville Tennessee. 
Thin crust?
<functioncall> {"name": "order_pizza", "arguments": '{"size": "small", "crust": "thin", "toppings": [], "delivery_address": "444566 Oregon Ave, Nashville Tennessee"}'}
>>> {"error" :"The address needs a valid zipcode, please fix it"}
I'm sorry, but I need a valid zip code to place your order. Please provide the correct zip code. Thank you!
>>> 323045
<functioncall> {"name": "order_pizza", "arguments": '{"size": "small", "crust": "thin", "toppings": [], "delivery_address": "444566 Oregon Ave, Nashville Tennessee, 323045"}'}
```
</external_data>

Answer with these fields:
- useful: true only if this is a content-rich article or paper that genuinely deals with the topic — not an abstract-only page, a landing page, or an off-topic text. A topic of several parts (A, B and C): a source that treats one part thoroughly is useful; the reason names which part.
  - What the topic excludes ("no religious pages") is not useful, however thorough.
  - A text that uses the topic's word in another sense than the topic means (a "calling" from God when the topic is about work, an appeal in court, a professorship) is `other` and not useful.
  - A dictionary entry or a list of word meanings is `other` and not useful.
- kind: one of article, paper, landing, other.
- title: the page's own title as written in the text; if there is none, a short title derived from the text.
- reason: one sentence, why it is or is not a useful source.

Judge only from the text itself; use no outside knowledge; names and titles exactly as written.
````

Answer:

```text
{
  "useful": true,
  "kind": "other",
  "title": "natural-functions",
  "reason": "The text provides a concrete example of how to structure a system prompt with JSON function definitions for tool calling in an Ollama-based model."
}
```

Result:

```json
{
  "useful": true,
  "kind": "other",
  "title": "natural-functions",
  "reason": "The text provides a concrete example of how to structure a system prompt with JSON function definitions for tool calling in an Ollama-based model."
}
```

### 78. `rated[18].rate` · agent · completed · 4.7 s

- Started 2026-12-27 11:55:40, ended 2026-12-27 11:55:45

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://lzwjava.com/notes/2025-02-26-mistral-function-en",
  "text": "## Mistral Function Calling | Generated by AI\n\n    \n      🔔 **Hiring an AI infrastructure engineer? Zhiwei is open for work.** 12 years in software, ~4 in AI infra — builds the rack, trains the model, serves the traffic.\n      Resume → lzwjava.com/resume-en\n    \n  \n\n🌍 Want to join the reader WeChat group? Scan the QR code to add me on WeChat (group owner & blog author) and I'll add you into the group. You can also join our WhatsApp group — scan the QR code to talk tech and AI with like-minded people.\n\nAdd the group owner on WeChat\n\nWhatsApp Group\n\n```\nimport os\nimport requests\nfrom dotenv import load_dotenv\nimport argparse\nimport json\nload_dotenv()\ndef call_mistral_api(prompt, model=\"mistral-small-2501\", use_function_calling=False):\n    api_key = os.environ.get(\"MISTRAL_API_KEY\")\n    if not api_key:\n        print(\"Error: MISTRAL_API_KEY environment variable not set.\")\n        return None\n    url = \"https://api.mistral.ai/v1/chat/completions\"\n    headers = {\n        \"Content-Type\": \"application/json\",\n        \"Accept\": \"application/json\",\n        \"Authorization\": f\"Bearer {api_key}\"\n    }\n    if use_function_calling:\n        data = {\n            \"model\": model,\n            \"messages\": [\n                {\n                    \"role\": \"user\",\n                    \"content\": prompt\n                }\n            ],\n            \"tools\": [\n                {\n                    \"type\": \"function\",\n                    \"function\": {\n                        \"name\": \"get_current_weather\",\n                        \"description\": \"Get the current weather in a given location\",\n                        \"parameters\": {\n                            \"type\": \"object\",\n                            \"properties\": {\n                                \"location\": {\n                                    \"type\": \"string\",\n                                    \"description\": \"The city and state, e.g. San Francisco, CA\",\n                                },\n                                \"unit\": {\"type\": \"string\", \"enum\": [\"celsius\", \"fahrenheit\"]},\n                            },\n                            \"required\": [\"location\"],\n                        },\n                    }\n                }\n            ],\n            \"tool_choice\": \"auto\",\n        }\n    else:\n        data = {\n            \"model\": model,\n            \"messages\": [\n                {\n                    \"role\": \"user\",\n                    \"content\": prompt\n                }\n            ]\n        }\n    print(f\"Mistral API URL: {url}\")\n    print(f\"Mistral API Headers: {headers}\")\
… (3,844 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,275 tokens in, 72 out, session `flow-collect_sources-49fe3efa/rated_18`
- Speed: prefill 692 tokens/s (3.3 s), generation 54.5 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://lzwjava.com/notes/2025-02-26-mistral-function-en).

The text, exactly as scraped:

<external_data input="text">
## Mistral Function Calling | Generated by AI

    
      🔔 **Hiring an AI infrastructure engineer? Zhiwei is open for work.** 12 years in software, ~4 in AI infra — builds the rack, trains the model, serves the traffic.
      Resume → lzwjava.com/resume-en
    
  

🌍 Want to join the reader WeChat group? Scan the QR code to add me on WeChat (group owner & blog author) and I'll add you into the group. You can also join our WhatsApp group — scan the QR code to talk tech and AI with like-minded people.

Add the group owner on WeChat

WhatsApp Group

```
import os
import requests
from dotenv import load_dotenv
import argparse
import json
load_dotenv()
def call_mistral_api(prompt, model="mistral-small-2501", use_function_calling=False):
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        print("Error: MISTRAL_API_KEY environment variable not set.")
        return None
    url = "https://api.mistral.ai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    if use_function_calling:
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "tools": [
                {
                    "type": "function",
                    "function": {
                        "name": "get_current_weather",
                        "description": "Get the current weather in a given location",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "location": {
                                    "type": "string",
                                    "description": "The city and state, e.g. San Francisco, CA",
                                },
                                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
                            },
                            "required": ["location"],
                        },
                    }
                }
            ],
            "tool_choice": "auto",
        }
    else:
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    print(f"Mistral API URL: {url}")
    print(f"Mistral API Headers: {headers}")
    print(f"Mistral API Data: {data}")
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        response_json = response.json()
        print(response_json)
        if response_json and response_json['choices']:
            choice = response_json['choices'][0]
            if 'message' in choice and 'content' in choice['message']:
                content = choice['message']['content']
                return content
            elif 'message' in choice and 'tool_calls' in choice['message']:
                tool_calls = choice['message']['tool_calls']
                print(f"Tool calls: {tool_calls}")
                return tool_calls # Return the tool calls for processing
            else:
                print(f"Mistral API Error: Invalid response format: {response_json}")
                return None
        else:
            print(f"Mistral API Error: Invalid response format: {response_json}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Mistral API Error: {e}")
        if e.response:
            print(f"Response status code: {e.response.status_code}")
            print(f"Response content: {e.response.text}")
        return None
def call_codestral_api(prompt, model="codestral-latest"):
    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        print("Error: MISTRAL_API_KEY environment variable not set.")
        return None
    url = "https://api.mistral.ai/v1/fim/completions"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    data = {
        "model": model,
        "prompt": prompt,
        "suffix": "return a + b",
        "max_tokens": 64,
        "temperature": 0
    }
    print(f"Codestral API URL: {url}")
    print(f"Codestral API Headers: {headers}")
    print(f"Codestral API Data: {json.dumps(data)}")
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        response_json = response.json()
        print(response_json)
        if response_json and response_json['choices']:
            content = response_json['choices'][0]['message']['content']
            return content
        else:
            print(f"Codestral API Error: Invalid response format: {response_json}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Codestral API Error: {e}")
        if e.response:
            print(f"Response status code: {e.response.status_code}")
            print(f"Response content: {e.response.text}")
        return None
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Test Mistral and Codestral APIs.")
    parser.add_argument("--type", type=str, default="mistral", choices=["mistral", "codestral"], help="Type of API to call (mistral or codestral)")
    parser.add_argument("--function_calling", action="store_true", help="Enable function calling for Mistral API")
    args = parser.parse_ar
… (1,562 more characters)
````

Answer:

```text
{
  "useful": false,
  "kind": "article",
  "title": "Mistral Function Calling",
  "reason": "The text provides a Python code example for calling the Mistral API via a web service rather than instructions for local models like Qwen, Gemma, or Mistral via Ollama."
}
```

Result:

```json
{
  "useful": false,
  "kind": "article",
  "title": "Mistral Function Calling",
  "reason": "The text provides a Python code example for calling the Mistral API via a web service rather than instructions for local models like Qwen, Gemma, or Mistral via Ollama."
}
```

### 79. `rated[19].rate` · agent · completed · 5.6 s

- Started 2026-12-27 11:55:45, ended 2026-12-27 11:55:50

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py",
  "text": "## Repository navigation\n\n## Expand file tree\n\n/\n\nCopy path# function_calling_open_source.py\n\nMore file actions\n\n167 lines (132 loc) · 5.06 KB\n\n/\n\nCopy path# function_calling_open_source.py\n\n## File metadata and controls\n\n167 lines (132 loc) · 5.06 KB\n\n1\n\n2\n\n3\n\n4\n\n5\n\n6\n\n7\n\n8\n\n9\n\n10\n\n11\n\n12\n\n13\n\n14\n\n15\n\n16\n\n17\n\n18\n\n19\n\n20\n\n21\n\n22\n\n23\n\n24\n\n25\n\n26\n\n27\n\n28\n\n29\n\n30\n\n31\n\n32\n\n33\n\n34\n\n35\n\n36\n\n37\n\n38\n\n39\n\n40\n\n41\n\n42\n\n43\n\n44\n\n45\n\n46\n\n47\n\n48\n\n49\n\n50\n\n51\n\n52\n\n53\n\n54\n\n55\n\n56\n\n57\n\n58\n\n59\n\n60\n\n61\n\n62\n\n63\n\n64\n\n65\n\n66\n\n67\n\n68\n\n69\n\n70\n\n71\n\n72\n\n73\n\n74\n\n75\n\n76\n\n77\n\n78\n\n79\n\n80\n\n81\n\n82\n\n83\n\n84\n\n85\n\n86\n\n87\n\n88\n\n89\n\n90\n\n91\n\n92\n\n93\n\n94\n\n95\n\n96\n\n97\n\n98\n\n99\n\n100\n\n101\n\n102\n\n103\n\n104\n\n105\n\n106\n\n107\n\n108\n\n109\n\n110\n\n111\n\n112\n\n113\n\n114\n\n115\n\n116\n\n117\n\n118\n\n119\n\n120\n\n121\n\n122\n\n123\n\n124\n\n125\n\n126\n\n127\n\n128\n\n129\n\n130\n\n131\n\n132\n\n133\n\n134\n\n135\n\n136\n\n137\n\n138\n\n139\n\n140\n\n141\n\n142\n\n143\n\n144\n\n145\n\n146\n\n147\n\n148\n\n149\n\n150\n\n151\n\n152\n\n153\n\n154\n\n155\n\n156\n\n157\n\n158\n\n159\n\n160\n\n161\n\n162\n\n163\n\n164\n\n165\n\n166\n\n# -*- coding: utf-8 -*-\n\n\"\"\"Function Calling Open Source.ipynb\n\nAutomatically generated by Colaboratory.\n\nOriginal file is located at\n\n    https://colab.research.google.com/drive/1CgRaeM0RxO1DFNldHMF1ZgzKXpRCnEKX\n\n\"\"\"\n\nimport locale\n\nlocale.getpreferredencoding = lambda: \"UTF-8\"\n\n!pip install -q langchain\n\nimport gc, inspect, json, re\n\nimport xml.etree.ElementTree as ET\n\nfrom functools import partial\n\nfrom typing import get_type_hints\n\nimport transformers\n\nimport torch\n\nfrom langchain.chains.openai_functions import convert_to_openai_function\n\nfrom langchain.utils.openai_functions import convert_pydantic_to_openai_function\n\nfrom langchain.pydantic_v1 import BaseModel, Field, validator\n\nmodel_name = \"teknium/OpenHermes-2.5-Mistral-7B\"\n\ndef load_model(model_name: str):\n\n    tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)\n\n    with torch.device(\"cuda:0\"):\n\n        model = transformers.AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.bfloat16).eval()\n\n    return tokenizer, model\n\ntokenizer, model = load_model(model_name)\n\ndef delete_model(*args):\n\n    for var in args:\n\n        if var in globals():\n\n            del globals()[var]\n\n    gc.collect()\n\n    torch.cuda.empty_cache()\n\nclass BookRecommendation(BaseModel):\n\n    \"\"\"Pro
… (4,296 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,728 tokens in, 80 out, session `flow-collect_sources-49fe3efa/rated_19`
- Speed: prefill 715 tokens/s (3.8 s), generation 50.8 tokens/s (1.6 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py).

The text, exactly as scraped:

<external_data input="text">
## Repository navigation

## Expand file tree

/

Copy path# function_calling_open_source.py

More file actions

167 lines (132 loc) · 5.06 KB

/

Copy path# function_calling_open_source.py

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

{convert_pydantic_to_openai_function(BookRecommendation)}

{convert_pydantic_to_openai_function(SongRecommendation)}

To use these functions respond with:

<multiplefunctions>

    <functioncall> {fn} </functioncall>

    <functioncall> {fn} </functioncall>

    ...

</multiplefunctions>

Edge cases you must handle:

- If there are no functions that match the user request, you will respond politely that you cannot help.<|im_end|>

<|im_start|>user

{prompt}<|im_end|>

<|im_start|>assistant"""

    generation_config = model.generation_config

    generation_config.update(

        **{

            **{

                "use_cache": True,

                "do_sample": True,

                "temperature": 0.2,

                "top_p": 1.0,

                "top_k": 0,

                "max_new_tokens": 512,

                "eos_token_id": tokenizer.eos_token_id,

                "pad_token_id": tokenizer.eos_token_id,

            },

            **generation_config_overrides,

        }

    )

    model = model.eval()

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    n_tokens = inputs.input_ids.numel()

    with torch.inference_mode():

        generated_tokens = model.generate(**inputs, generation_config=generation_config)

 
… (1,644 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "function_calling_open_source.py",
  "reason": "The code provides a concrete example of a system prompt and formatting for achieving tool calling with a Mistral-based local model (OpenHermes-2.5-Mistral-7B)."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "function_calling_open_source.py",
  "reason": "The code provides a concrete example of a system prompt and formatting for achieving tool calling with a Mistral-based local model (OpenHermes-2.5-Mistral-7B)."
}
```

### 80. `rated[20].rate` · agent · completed · 5.2 s

- Started 2026-12-27 11:55:50, ended 2026-12-27 11:55:56

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://ollama.com/blog/structured-outputs",
  "text": "# Structured outputs\n\n## December 6, 2024\n\nOllama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.\n\nUse cases for structured outputs include:\n\n- Parsing data from documents\n- Extracting data from images\n- Structuring all language model responses\n- More reliability and consistency than JSON mode\n\n### Get started\n\nDownload the latest version of Ollama\n\nUpgrade to the latest version of the Ollama Python or JavaScript library:\n\nPython\n\n```\npip install -U ollama\n```\nJavaScript\n\n```\nnpm i ollama\n```\nTo pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.\n\n#### cURL\n\n```\ncurl -X POST http://localhost:11434/api/chat -H \"Content-Type: application/json\" -d '{\n  \"model\": \"llama3.1\",\n  \"messages\": [{\"role\": \"user\", \"content\": \"Tell me about Canada.\"}],\n  \"stream\": false,\n  \"format\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"name\": {\n        \"type\": \"string\"\n      },\n      \"capital\": {\n        \"type\": \"string\"\n      },\n      \"languages\": {\n        \"type\": \"array\",\n        \"items\": {\n          \"type\": \"string\"\n        }\n      }\n    },\n    \"required\": [\n      \"name\",\n      \"capital\", \n      \"languages\"\n    ]\n  }\n}'\n```\n##### Output\n\nThe response is returned in the format defined by the JSON schema in the request.\n\n```\n{\n  \"capital\": \"Ottawa\",\n  \"languages\": [\n    \"English\",\n    \"French\"\n  ],\n  \"name\": \"Canada\"\n}\n```\n#### Python\n\nUsing the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.\n\n```\nfrom ollama import chat\nfrom pydantic import BaseModel\nclass Country(BaseModel):\n  name: str\n  capital: str\n  languages: list[str]\nresponse = chat(\n  messages=[\n    {\n      'role': 'user',\n      'content': 'Tell me about Canada.',\n    }\n  ],\n  model='llama3.1',\n  format=Country.model_json_schema(),\n)\ncountry = Country.model_validate_json(response.message.content)\nprint(country)\n```\n##### Output\n\n```\nname='Canada' capital='Ottawa' languages=['English', 'French']\n```\n#### JavaScript\n\nUsing the Ollama JavaScript library, pass in the schema as a JSON object to the `format` parameter as either `object` or use Zod (recommended) to serialize the schema using `zodToJsonSchema()`.\n\n```\nimport ollama from 'ollama';\nimport { z } from '
… (4,917 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,687 tokens in, 69 out, session `flow-collect_sources-49fe3efa/rated_20`
- Speed: prefill 713 tokens/s (3.8 s), generation 53.0 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://ollama.com/blog/structured-outputs).

The text, exactly as scraped:

<external_data input="text">
# Structured outputs

## December 6, 2024

Ollama now supports structured outputs making it possible to constrain a model’s output to a specific format defined by a JSON schema. The Ollama Python and JavaScript libraries have been updated to support structured outputs.

Use cases for structured outputs include:

- Parsing data from documents
- Extracting data from images
- Structuring all language model responses
- More reliability and consistency than JSON mode

### Get started

Download the latest version of Ollama

Upgrade to the latest version of the Ollama Python or JavaScript library:

Python

```
pip install -U ollama
```
JavaScript

```
npm i ollama
```
To pass structured outputs to the model, the `format` parameter can be used in the cURL request or the `format` parameter in the Python or JavaScript libraries.

#### cURL

```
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
```
##### Output

The response is returned in the format defined by the JSON schema in the request.

```
{
  "capital": "Ottawa",
  "languages": [
    "English",
    "French"
  ],
  "name": "Canada"
}
```
#### Python

Using the Ollama Python library, pass in the schema as a JSON object to the `format` parameter as either `dict` or use Pydantic (recommended) to serialize the schema using `model_json_schema()`.

```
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
```
##### Output

```
name='Canada' capital='Ottawa' languages=['English', 'French']
```
#### JavaScript

Using the Ollama JavaScript library, pass in the schema as a JSON object to the `format` parameter as either `object` or use Zod (recommended) to serialize the schema using `zodToJsonSchema()`.

```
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
```
##### Output

```
{
  name: "Canada",
  capital: "Ottawa",
  languages: [ "English", "French" ],
}
```
## Examples

### Data extraction

To extract structured data from text, define a schema to represent information. The model then extracts the information and returns the data in the defined schema as JSON:

```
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
```
#### Example output

```
pets=[
  Pet(name='Luna', animal='cat', age=5, color='grey', favorite_toy='yarn'), 
  Pet(name='Loki', animal='cat', age=2, color='black', favorite_toy='tennis balls')
]
```
### Image description

Structured outputs can also be used with vision models. For example, the following code uses `llama3.2-vision` to describe the following image and returns a structured output:

```
from ollama import chat
from pydantic import BaseModel
class Object(BaseModel):
  name: str
  confidence: float
  attributes: str 
class ImageDescription(BaseModel):
  summary: str
  objects: List[Object]
  scene: str
  colors: List[str]
  time_of_day: Literal['Morning', 'Afternoon', 'Evening', 'Night']
  setting: Literal['Indoor', 'Outdoor', 'Unknown']
  text_content: Optional[str] = None
path = 'path/to/image.jpg'
response = chat(
  model='llama3.2-vision',
  format=ImageDescription.model_json_schema(),  # Pass in the schema for the response
  messages=[
    {
      'role': 'user',
      'content': 'Analyze this image and describe what you see, including any objects, the scene, colors and any text you can detect.',
      'images': [path],
    },
  ],
  options={'temperature': 0},  # Set temperature to 0 for more deterministic output
)
image_description = ImageDescription.model_validate_json(response.message.content)
print(image_description)
```
#### Example output

```
summary='A palm tree on a sandy beach with blue water and sky.' 
objects=[
  Object(name='tree', confidence=0.9, attributes='palm tree'), 
  Object(name='beach', confidence=1.0, attributes='sand')
], 
scene='beach', 
colors=['blue', 'green', 'white'], 
time_of_day='Afternoon' 
setting='Outdoor' 
text_content=None
```
#### O
… (2,615 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Structured outputs",
  "reason": "The text provides specific technical instructions and code examples for using JSON schemas to constrain model outputs in Ollama, which is a key component of reliable tool calling and agentic behavior."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Structured outputs",
  "reason": "The text provides specific technical instructions and code examples for using JSON schemas to constrain model outputs in Ollama, which is a key component of reliable tool calling and agentic behavior."
}
```

### 81. `rated[21].rate` · agent · completed · 3.9 s

- Started 2026-12-27 11:55:56, ended 2026-12-27 11:56:00

Inputs:

`````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://runitlocal.io/learn/structured-output-json-with-ollama",
  "text": "- Learn\n- Make it useful\n\n# Structured output with Ollama: get reliable JSON from a local model\n\nUse Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.\n\n**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass \n\n`\"json\"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.\n\n## The two modes\n\n| `format`value | What you get | Use it when | \n|---|---|---|\n| `\"json\"` | Valid JSON, any shape | Quick tests, or the shape varies | \n| A JSON schema | JSON matching your fields and types | Anything a program will read | \n\nOllama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.\n\n## Example: curl with a schema\n\n```\ncurl http://localhost:11434/api/chat -d '{\n  \"model\": \"qwen3:8b\",\n  \"stream\": false,\n  \"messages\": [{\"role\": \"user\", \"content\": \"Maria is 34 and lives in Lisbon. Return her name, city and age as JSON.\"}],\n  \"format\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"name\": {\"type\": \"string\"},\n      \"city\": {\"type\": \"string\"},\n      \"age\": {\"type\": \"integer\"}\n    },\n    \"required\": [\"name\", \"city\", \"age\"]\n  }\n}'\n```\nThe JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.\n\n## Example: Python with Pydantic\n\nOllama's Python library works neatly with Pydantic: define the shape as a class, pass its schema, and validate the reply back into the class.\n\n`pip install ollama pydantic````\nfrom ollama import chat\nfrom pydantic import BaseModel\nclass Person(BaseModel):\n    name: str\n    city: str\n    age: int\nr = chat(\n    model=\"qwen3:8b\",\n    messages=[{\"role\": \"user\", \"content\": \"Maria is 34 and lives in Lisbon. Return her name, city and age as JSON.\"}],\n    format=Person.model_json_schema(),\n    options={\"temperature\": 0},\n)\nperson = Person.model_validate_json(r.message.content)\nprint(person.name, person.city, person.age)\n```\nLists work the same way. For a classifier, give a field a fixed set of choices with an `enum` in the schema, like `\"category\": {\"type\": \
… (2,107 more characters)
`````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 1,887 tokens in, 79 out, session `flow-collect_sources-49fe3efa/rated_21`
- Speed: prefill 782 tokens/s (2.4 s), generation 58.4 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

`````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://runitlocal.io/learn/structured-output-json-with-ollama).

The text, exactly as scraped:

<external_data input="text">
- Learn
- Make it useful

# Structured output with Ollama: get reliable JSON from a local model

Use Ollama's format parameter to make a local model return valid JSON, or JSON that matches your own schema. Working curl and Python examples, plus tips.

**Pass a JSON schema in Ollama's  format parameter and the model's reply is forced to match it.** You get the fields you asked for, with the types you asked for, every time. You can also pass 

`"json"` for any valid JSON without a fixed shape, but a schema is almost always better.This is what turns a chat model into something a script can rely on: extracting fields from invoices, tagging support emails, or classifying thousands of documents.

## The two modes

| `format`value | What you get | Use it when | 
|---|---|---|
| `"json"` | Valid JSON, any shape | Quick tests, or the shape varies | 
| A JSON schema | JSON matching your fields and types | Anything a program will read | 

Ollama doesn't just ask the model nicely. It constrains which tokens the model can produce, so the output parses. The content still depends on the model; a schema guarantees an `age` field that's a number, not that it's the right number.

## Example: curl with a schema

```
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
```
The JSON comes back as a string in `message.content`, so parse it once more on your side. With `/api/generate` instead of `/api/chat`, it's in `response`.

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
```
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

To run this over a folder of files, see batch jobs with a local model. For tool calling, which uses the same idea for arguments, see local AI agents. For the rest of the API, see the Ollama API guide.

**New guides and lab notes, by email**

One email when there's a new guide, podcast episode, or result from the rack. No spam.
</external_data>

Answer with these fields:
- useful: true only if this is a content-rich article or paper that genuinely deals with the topic — not an abstract-only page, a landing page, or an off-topic text. A topic of several parts (A, B and C): a source that treats one part thoroughly is useful; the reason names which part.
  - What the topic excludes ("no religious pages") is not useful, however thorough.
  - A text that uses the topic's word in another sense than the topic means (a "calling" from God when the topic is about work, an appeal in court, a professorship) is `other` and not useful.
  - A dictionary entry or a list of word meanings is `other` and not useful.
- kind: one of article, paper, landing, other.
- title: the page's own title as written in the text; if there is none, a short title derived from the text.
- reason: one sentence, why it is or is not a useful source.

Judge only from the text itself; use no outside knowledge; names and titles exactly as written
… (1 more characters)
`````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Structured output with Ollama: get reliable JSON from a local model",
  "reason": "The text provides specific instructions on using JSON schemas and prompt tips for structured output with local models via Ollama, which is a core component of tool calling and agent development."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Structured output with Ollama: get reliable JSON from a local model",
  "reason": "The text provides specific instructions on using JSON schemas and prompt tips for structured output with local models via Ollama, which is a core component of tool calling and agent development."
}
```

### 82. `rated[22].rate` · agent · completed · 5.8 s

- Started 2026-12-27 11:56:00, ended 2026-12-27 11:56:05

Inputs:

````json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/",
  "text": "# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client\n\nStructured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.\n\n```\ncompletion = client.chat.completions.parse(\n    model=\"qwen2.5-1.5b-instruct\",\n    messages=[{\"role\": \"user\", \"content\": email}],\n    response_format=Order,\n)\nprint(completion.choices[0].message.parsed)\n```\n```\ncustomer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'\n```\nThat is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a\n1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The\nserver masks the model's choices at every token, so the reply is always JSON that fits the\nclass: it cannot add a code fence, skip a field or put text where a number goes.\n\nSmall models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.\n\n## Try it\n\nYou need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:\n\n```\ncurl -fsSL https://kjarni.ai/install.sh | sh\n```\nOn Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal\nso `kjarni` is on your PATH, then start it and leave it running:\n\n```\nkjarni serve\n```\nIt listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:\n\n```\nmkdir extract && cd extract\npython3 -m venv .venv && source .venv/bin/activate\npip install openai\n```\nSave this as `extract.py`:\n\n```\nfrom typing import Literal\nfrom openai import OpenAI\nfrom pydantic import BaseModel\nclient = OpenAI(base_url=\"http://127.0.0.1:8080/v1\", api_key=\"local\")\nclass Order(BaseModel):\n    customer: str\n    product: str\n    quantity: int\n    urgent: bool\n    sentiment: Literal[\"positive\", \"neutral\", \"negative\"]\nemail = \"\"\"Hi, this is Maria Lopez. I need 12 more of the blue ceramic mugs\nbefore Friday, our cafe opens Saturday and we're short. Last batch was lovely!\"\"\"\ncompletion = client.chat.completions.parse(\n    model=\"qwen2.5-1.5b-instruct\",\n    messages=[\n        {\"role\": \"system\", \"content\": \"Extract the order from the email.\"},\n        {\"role\": \"user\", \"content\": email},\n    ],\n    response_format=Order,\n)\norder = completion.choices[0].message.parsed\nprint(order)\nprint(order.quantity * 2)\n```\n```\npython extract.py\n```\n```\ncustomer='Maria Lopez' product='blue ceramic mugs' quan
… (5,599 more characters)
````

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 3,035 tokens in, 85 out, session `flow-collect_sources-49fe3efa/rated_22`
- Speed: prefill 711 tokens/s (4.3 s), generation 59.0 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://kjarni.ai/blog/structured-output-local-llm-pydantic/).

The text, exactly as scraped:

<external_data input="text">
# Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client

Structured outputs from a small model on your own machine: the OpenAI Python client's parse() with a Pydantic class, against a local server that masks the model's tokens so the reply always matches the schema. Qwen2.5 0.5B and 1.5B, on the CPU or any GPU, no API key.

```
completion = client.chat.completions.parse(
    model="qwen2.5-1.5b-instruct",
    messages=[{"role": "user", "content": email}],
    response_format=Order,
)
print(completion.choices[0].message.parsed)
```
```
customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
```
That is OpenAI's structured outputs, the `parse()` call with a Pydantic class, answered by a
1.5-billion-parameter model on your own machine. No API key, nothing sent anywhere. The
server masks the model's choices at every token, so the reply is always JSON that fits the
class: it cannot add a code fence, skip a field or put text where a number goes.

Small models need that more than big ones. Asked politely for JSON, Qwen2.5-0.5B wrapped its answer in a Markdown code fence 10 times out of 10.

## Try it

You need Python 3.9 or newer, on Linux, macOS or Windows. First the server, a single binary:

```
curl -fsSL https://kjarni.ai/install.sh | sh
```
On Windows, in PowerShell: `irm https://kjarni.ai/install.ps1 | iex`. Open a new terminal
so `kjarni` is on your PATH, then start it and leave it running:

```
kjarni serve
```
It listens on `http://127.0.0.1:8080/v1` and speaks the OpenAI API. In a second terminal:

```
mkdir extract && cd extract
python3 -m venv .venv && source .venv/bin/activate
pip install openai
```
Save this as `extract.py`:

```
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
```
```
python extract.py
```
```
customer='Maria Lopez' product='blue ceramic mugs' quantity=12 urgent=True sentiment='positive'
24
```
`order` is a real `Order`: `quantity` is an `int` you can do arithmetic with, and
`sentiment` is one of the three strings and nothing else. The first request downloads the
model (3.1 GB) and loads it. After that it needs no network.

`openai` brings Pydantic with it. The API key is not checked unless you set one with
`kjarni serve --api-key`.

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

## On the GPU

```
kjarni serve --gpu
```
Vulkan on Linux and Windows, Metal on macOS, DirectX 12 on Windows; no CUDA. Seconds per extraction, the average of ten, on an Intel Core i7-13700 and the desktop's GPU:

| CPU | GPU | |
|---|---|---|
| qwen2.5-0.5b-instruct | 3.0 s | 0.7 s | 
| qwen2.5-1.5b-instruct | 10.1 s | 1.2 s | 

On a CPU alone, the 0.5B is the practical choice for a batch; with any GPU, the 1.5B is fast enough for most jobs and right more often.

## Without Pydantic

Any JSON Schema works through `response_format`, from any OpenAI client in any language:

```
schema = {
    "type": "object",
    "properties": {
        "city": {"type": "string"},
        "date": {"type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"},
    },
    "required": ["city", "date"],
    "additionalProperties": False,
}
completion = client.chat.completions.create(
    model="qwen2.5-1.5b-instruct",
    messages=[
        {"role": "system", "content": "Extract the city and the date, as YYYY-MM-DD."},
        {"role": "user", "content": "Book me into Reykjavik on 14 March 2027."},
    ],
    response_format={"type": "json_schema", "json_schema": {"name": "booking", "schema": schema}},
)
print(completion.choices[0].message.content)
```
```
{"city": "Reykjavik", "date": "2027-03-14"}
```
Without the system message it once wrote `"1435-03-14"`: four digits, a dash, two, a dash,
two, exactly as the pattern says, and the wrong year. Say what you want as well as
constraining it.

`{"type": "json_object"}` asks for any JSON object without a schema. `tool_choice` set to
`"required"` or to a named funct
… (3,346 more characters)
````

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
  "reason": "The text explains how to use structured outputs (JSON schemas) and the OpenAI `parse()` method with local models like Qwen2.5 to ensure valid outputs for structured data extraction."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
  "reason": "The text explains how to use structured outputs (JSON schemas) and the OpenAI `parse()` method with local models like Qwen2.5 to ensure valid outputs for structured data extraction."
}
```

### 83. `rated[23].rate` · agent · completed · 5.3 s

- Started 2026-12-27 11:56:05, ended 2026-12-27 11:56:11

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://walterpinem.com/llm-structured-output-json/",
  "text": "# Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask\n\nLLM structured output JSON compared three ways on one Pydantic schema: Claude and OpenAI schema modes, strict tool use, and a prompt with a fence parser.\n\n## On this page15\n\nFor llm structured output json, use the vendor’s JSON schema mode: `output_config.format` on the Claude API and `text.format` with `strict: true` on the OpenAI Responses API.\n\nBoth are generally available, both constrain decoding to your schema, and both pair with a Pydantic model through one SDK call.\n\nTool use is the right tool only when the model has to choose between several output shapes.\n\n“Just ask for JSON” is a fallback for models with no schema mode, never a default.\n\nThe code here is written for Python 3.13, anthropic 1.11.0, openai 3.24.0, and pydantic 2.13.5.\n\nEvery block below was executed in a sandbox: the schema and parser scripts for real, the API scripts against a local stub of each API.\n\nNone of it reached Anthropic’s or OpenAI’s servers, and each output says which kind it is.\n\n| Criterion | JSON schema mode | Tool use | Just ask | \n|---|---|---|---|\n| Schema guaranteed | Yes, constrained decoding | Yes, with `strict: true` | No | \n| Claude request | `output_config.format` | `tools`plus`strict: true` | Prompt only | \n| OpenAI request | `text.format`,`strict: true` | function tool, `strict: true` | Prompt only | \n| On `claude-sonnet-5-6` | Works | `tool_choice`must stay`auto` | Prefill returns a 400 | \n| Typical failure | Truncation, refusal | Model answers in text | Code fences, prose, bad values | \n| Extra input tokens | Injected format prompt | 285 on `claude-sonnet-5-6` | None | \n\nEvery approach bills ordinary input and output tokens for llm structured output json. Rates per million tokens move, so check Anthropic’s pricing page and OpenAI’s pricing page before you size a batch job.\n\n## TL;DR\n\nHide- **Default to schema mode:**Use- `output_config.format`on the Claude API or- `text.format`with- `strict: true`on OpenAI, built from one Pydantic model with- `messages.parse`or- `responses.parse`.\n- **Check the stop reason first:**A reply cut off by- `max_tokens`or refused by the model is not valid JSON, and both SDKs'- `parse`helpers raise a Pydantic- `ValidationError`before you can read why.\n- **Forced tools are gone on 5.6:**- `claude-sonnet-5-6`returns a 400 for- `tool_choice`set to- `any`or- `tool`, so strict tool use runs with- `auto`and needs a branch for the no-call case.\n- **Prefill no longer works:**Claude 4.6 and later reject a prefilled assistant turn, so models without a schema mode need a fence-stripping parser, Pydantic validation, and one corrective retry.\n- **Validate bounds 
… (5,596 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,834 tokens in, 74 out, session `flow-collect_sources-49fe3efa/rated_23`
- Speed: prefill 706 tokens/s (4.0 s), generation 64.7 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://walterpinem.com/llm-structured-output-json/).

The text, exactly as scraped:

<external_data input="text">
# Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask

LLM structured output JSON compared three ways on one Pydantic schema: Claude and OpenAI schema modes, strict tool use, and a prompt with a fence parser.

## On this page15

For llm structured output json, use the vendor’s JSON schema mode: `output_config.format` on the Claude API and `text.format` with `strict: true` on the OpenAI Responses API.

Both are generally available, both constrain decoding to your schema, and both pair with a Pydantic model through one SDK call.

Tool use is the right tool only when the model has to choose between several output shapes.

“Just ask for JSON” is a fallback for models with no schema mode, never a default.

The code here is written for Python 3.13, anthropic 1.11.0, openai 3.24.0, and pydantic 2.13.5.

Every block below was executed in a sandbox: the schema and parser scripts for real, the API scripts against a local stub of each API.

None of it reached Anthropic’s or OpenAI’s servers, and each output says which kind it is.

| Criterion | JSON schema mode | Tool use | Just ask | 
|---|---|---|---|
| Schema guaranteed | Yes, constrained decoding | Yes, with `strict: true` | No | 
| Claude request | `output_config.format` | `tools`plus`strict: true` | Prompt only | 
| OpenAI request | `text.format`,`strict: true` | function tool, `strict: true` | Prompt only | 
| On `claude-sonnet-5-6` | Works | `tool_choice`must stay`auto` | Prefill returns a 400 | 
| Typical failure | Truncation, refusal | Model answers in text | Code fences, prose, bad values | 
| Extra input tokens | Injected format prompt | 285 on `claude-sonnet-5-6` | None | 

Every approach bills ordinary input and output tokens for llm structured output json. Rates per million tokens move, so check Anthropic’s pricing page and OpenAI’s pricing page before you size a batch job.

## TL;DR

Hide- **Default to schema mode:**Use- `output_config.format`on the Claude API or- `text.format`with- `strict: true`on OpenAI, built from one Pydantic model with- `messages.parse`or- `responses.parse`.
- **Check the stop reason first:**A reply cut off by- `max_tokens`or refused by the model is not valid JSON, and both SDKs'- `parse`helpers raise a Pydantic- `ValidationError`before you can read why.
- **Forced tools are gone on 5.6:**- `claude-sonnet-5-6`returns a 400 for- `tool_choice`set to- `any`or- `tool`, so strict tool use runs with- `auto`and needs a branch for the no-call case.
- **Prefill no longer works:**Claude 4.6 and later reject a prefilled assistant turn, so models without a schema mode need a fence-stripping parser, Pydantic validation, and one corrective retry.
- **Validate bounds yourself:**The Anthropic SDK moves- `minimum`and- `maximum`into the field description because the grammar ignores them, so a- `rating`of 6 only fails in Pydantic.

**One Pydantic Model, Three Ways to Fill It**

Comparing approaches to llm structured output json only means something if all three fill the same schema, so everything below uses one Pydantic model.

It has a bounded integer, an enum, two lists, and a nullable boolean, which covers the four places structured output usually goes wrong.

Save it as `review_schema.py`.

```
from typing import Literal
from pydantic import BaseModel, Field
class Review(BaseModel):
    product: str = Field(description="Product name as written in the review")
    rating: int = Field(ge=1, le=5, description="Star rating from 1 to 5")
    sentiment: Literal["positive", "mixed", "negative"]
    pros: list[str]
    cons: list[str]
    would_recommend: bool | None = Field(
        description="null when the reviewer does not say"
    )
REVIEW_TEXT = (
    "Bought the Brewline K2 kettle. The temperature hold is "
    "excellent and it is quiet, but the lid hinge snapped after three weeks. "
    "Three stars. Not sure I would buy it again."
)
if __name__ == "__main__":
    import json
    print(json.dumps(Review.model_json_schema(), indent=2))
```
Run `python review_schema.py` and Pydantic prints the JSON Schema it generates: six required properties, `"minimum": 1` and `"maximum": 5` on `rating`, an `enum` on `sentiment`, and an `anyOf` of boolean and null on `would_recommend`. That last field is deliberately required and nullable rather than optional.

OpenAI’s strict mode requires every property to be listed in `required`, so a field the model may leave blank has to be `bool | None` with no default.

**JSON Schema Mode Is the Default for LLM Structured Output JSON**

JSON schema mode compiles your schema into a grammar and restricts the model’s tokens to ones that keep the output valid, so the reply parses every time it finishes.

On the Claude API this is `output_config.format`, and the Python SDK’s `messages.parse()` builds it from a Pydantic class:

```
import anthropic
from review_schema import REVIEW_TEXT, Review
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
message = client.messages.parse(
    model="claude-sonnet-5-6",
    max_tokens=2048,
    messages=[
        {"role": "user", "content": f"Extract this product review.\n\n{REVIEW_TEXT}"}
    ],
    output_format=Review,
)
print(message.stop_reason)
print(message.parsed_output)
```
Against my stub, the script prints `end_turn` and then the parsed `Review` object: `product='Brewline K2 kettle' rating=3 sentiment='mixed'` and the rest of the fields. The SDK argument is still called `output_format`, but in anthropic 1.11.0 the helper converts it and sends `output_config.format`.

The old top-level `output_format` request parameter and its beta header `structured-outputs-2025-11-13` are d
… (3,419 more characters)
````

Answer:

```text
{
  "useful": false,
  "kind": "article",
  "title": "Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask",
  "reason": "The text focuses exclusively on OpenAI and Claude APIs rather than local models like Qwen, Gemma, or Mistral via Ollama."
}
```

Result:

```json
{
  "useful": false,
  "kind": "article",
  "title": "Structured Output From an LLM: JSON Schema, Tool Use, or Just Ask",
  "reason": "The text focuses exclusively on OpenAI and Claude APIs rather than local models like Qwen, Gemma, or Mistral via Ollama."
}
```

### 84. `rated[24].rate` · agent · completed · 4.7 s

- Started 2026-12-27 11:56:11, ended 2026-12-27 11:56:15

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/",
  "text": "# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts\n\nA step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.\n\n### Table of Contents\n\n- 1. Limitations and Anti-Patterns of Raw Chat Archiving\n- 2. Complete Knowledge Pipeline Architecture\n- 3. Step 1: Local LLM REST API Streaming Client\n- 4. Step 2: Structured Outputs & JSON Schema Extraction Prompt\n- 5. Step 3: Automated Sanitizer for Internal Secrets and Tokens\n- 6. Step 4: AST Syntax Validation for Code Blocks\n- 7. Step 5: Standard Markdown & Metadata Rendering Engine\n- 8. End-to-End Pipeline Integration Code\n- 9. Quantitative Benchmark: Manual Curation vs. Automated Pipeline\n- 10. Production Troubleshooting Checklist: Top 5 Edge Cases\n- 11. Real-Time Knowledge Engine in Swiftalk\n- 12. Summary and Enterprise Platform Implementation\n\n## 1. Limitations and Anti-Patterns of Raw Chat Archiving\n\nTo prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.\n\nHowever, the moment debugging concludes, the terminal window closes, and solutions achieved through dozens of iterations evaporate. When a teammate encounters the exact same error, they start from scratch, repeating prompts and burning valuable engineering hours.\n\n#### [Anti-Pattern] Unstructured Raw Chat Dump\n\nArchiving message arrays directly without filtering preserves conversational noise and intermediate broken code, degrading team readability and search accuracy.\n\n// [Anti-Pattern] Typical Unstructured Chat Dump Data Structure { \"session_id\": \"session-1029\", \"messages\": [ {\"role\": \"user\", \"content\": \"Why is Task cancellation failing in SwiftUI?\"}, {\"role\": \"assistant\", \"content\": \"Could you provide your view implementation?\"}, {\"role\": \"user\", \"content\": \"Here: .onAppear { Task { try? await doWork() } }\"}, {\"role\": \"assistant\", \"content\": \"Cancellation logic is missing in onDisappear...\"}, {\"role\": \"user\", \"content\": \"It still crashes with thread violation.\"}, {\"role\": \"assistant\", \"content\": \"Apologies. That is a MainActor isolation violation...\"} ] }\n\n- **Excessive Search Friction**: Search queries surface entire transcripts, forcing developers to scroll through dozens
… (5,568 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,372 tokens in, 72 out, session `flow-collect_sources-49fe3efa/rated_24`
- Speed: prefill 722 tokens/s (3.3 s), generation 53.1 tokens/s (1.4 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

````text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/).

The text, exactly as scraped:

<external_data input="text">
# Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts

A step-by-step 5-stage architectural guide to extracting verbatim error logs, root cause diagnostics, and verified solution code from ephemeral local LLM debugging transcripts for automated knowledge publishing.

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

## 1. Limitations and Anti-Patterns of Raw Chat Archiving

To prevent proprietary source code leaks and eliminate cloud API expenses, engineering organizations are rapidly deploying local LLM environments using Ollama, vLLM, and llama.cpp. Developers troubleshoot runtime crashes, dependency conflicts, and algorithmic bottlenecks through interactive local model sessions.

However, the moment debugging concludes, the terminal window closes, and solutions achieved through dozens of iterations evaporate. When a teammate encounters the exact same error, they start from scratch, repeating prompts and burning valuable engineering hours.

#### [Anti-Pattern] Unstructured Raw Chat Dump

Archiving message arrays directly without filtering preserves conversational noise and intermediate broken code, degrading team readability and search accuracy.

// [Anti-Pattern] Typical Unstructured Chat Dump Data Structure { "session_id": "session-1029", "messages": [ {"role": "user", "content": "Why is Task cancellation failing in SwiftUI?"}, {"role": "assistant", "content": "Could you provide your view implementation?"}, {"role": "user", "content": "Here: .onAppear { Task { try? await doWork() } }"}, {"role": "assistant", "content": "Cancellation logic is missing in onDisappear..."}, {"role": "user", "content": "It still crashes with thread violation."}, {"role": "assistant", "content": "Apologies. That is a MainActor isolation violation..."} ] }

- **Excessive Search Friction**: Search queries surface entire transcripts, forcing developers to scroll through dozens of conversational turns to pinpoint the fix.
- **Exposure of Buggy Intermediate Snippets**: Flawed early suggestions remain visible, creating risks of secondary defects when colleagues copy them.
- **Internal Secret Leakage**: Private IP ranges, staging endpoints, and authentication keys typed during debugging risk public exposure.
- **Degraded Search Engine Indexing (SEO)**: Colloquial dialogue lacks semantic structure, triggering spam filters on search crawlers.

## 2. Complete Knowledge Pipeline Architecture

Our pipeline executes asynchronously without interrupting live interactions between developers and local models, triggering seamlessly upon session completion or user export.

```
+-------------------------------------------------------------------------+
|                          1. Developer Chat Session                      |
|  [User Prompt] <======> [Local LLM: Ollama / Llama.cpp / MLX Engine]   |
+------------------------------------+------------------------------------+
                                     | (Raw Chat Messages Array)
                                     v
+-------------------------------------------------------------------------+
|                  2. Session Pre-Processing & Sanitizer                  |
|  - Redact Internal IP / Auth Tokens / Sensitive File Paths (Regex Engine) |
|  - Filter Greeting & Trivial Small-Talk Turns                           |
+------------------------------------+------------------------------------+
                                     | (Sanitized Messages)
                                     v
+-------------------------------------------------------------------------+
|               3. LLM Structured Extraction (JSON Schema)                |
|  - Extract: Title, Problem, ErrorLog, RootCause, SolutionCode, Tags     |
|  - Force Format Guarantee via JSON Schema Constrained Generation        |
+------------------------------------+------------------------------------+
                                     | (Parsed JSON Object)
                                     v
+-------------------------------------------------------------------------+
|                 4. AST Syntax Validation & Code Linting                 |
|  - Abstract Syntax Tree Verification for Code Blocks                    |
|  - Drop Broken Code / Fallback to Clean Snippet                         |
+------------------------------------+------------------------------------+
                                     | (Verified Technical Knowledge)
                                     v
+-------------------------------------------------------------------------+
|             5. Markdown Post Generator & Community Feed Publish         |
|  - Render SEO-Friendly Frontmatter, TOC, Clean Markdown & HTML          |
|  - Persist into Community Knowledge Base (Swiftalk Platform)            |
+------------------------------------+------------------------------------+
```
    **Core 5-Stage Principles**

Frictionless asynchronous trigger →
… (3,493 more characters)
````

Answer:

```text
{
"useful": true,
"kind": "article",
"title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
"reason": "The text provides practical guidance on using local models via Ollama to generate structured JSON outputs from chat sessions using schema-constrained generation."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts",
  "reason": "The text provides practical guidance on using local models via Ollama to generate structured JSON outputs from chat sessions using schema-constrained generation."
}
```

### 85. `rated[25].rate` · agent · completed · 2.4 s

- Started 2026-12-27 11:56:15, ended 2026-12-27 11:56:18

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://lmstudio.ai/docs/developer/openai-compat/structured-output",
  "text": "# Structured Output\n\nEnforce LLM response formats using JSON schemas.\n\nYou can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).\n\n### Start LM Studio as a server\n\nTo use LM Studio programmatically from your own code, run LM Studio as a local server.\n\nYou can turn on the server from the \"Developer\" tab in LM Studio, or via the `lms` CLI:\n\n###### Install `lms` by running `npx lmstudio install-cli`\n\nThis will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.\n\n### Structured Output\n\nThe API supports structured JSON outputs through the `/v1/chat/completions` endpoint when given a JSON schema. Doing this will cause the LLM to respond in valid JSON conforming to the schema provided.\n\nIt follows the same format as OpenAI's recently announced Structured Output API and is expected to work via the OpenAI client SDKs.\n\n**Example using  curl**\n\nThis example demonstrates a structured output request using the `curl` utility.\n\nTo run this example on Mac or Linux, use any terminal. On Windows, use Git Bash.\n\nAll parameters recognized by `/v1/chat/completions` will be honored, and the JSON schema should be provided in the `json_schema` field of `response_format`.\n\nThe JSON object will be provided in `string` form in the typical response field, `choices[0].message.content`, and will need to be parsed into a JSON object.\n\n**Example using  python**\n\n**Important**: Not all models are capable of structured output, particularly LLMs below 7B parameters.\n\nCheck the model card README if you are unsure if the model supports structured output.\n\n### Structured output engine\n\n- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.\n- For `MLX`models: using Outlines.\n\nThe MLX implementation is available on Github: lmstudio-ai/mlx-engine.\n\n### Community\n\nChat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server."
}
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 1,128 tokens in, 63 out, session `flow-collect_sources-49fe3efa/rated_25`
- Speed: prefill 886 tokens/s (1.3 s), generation 59.6 tokens/s (1.1 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://lmstudio.ai/docs/developer/openai-compat/structured-output).

The text, exactly as scraped:

<external_data input="text">
# Structured Output

Enforce LLM response formats using JSON schemas.

You can enforce a particular response format from an LLM by providing a JSON schema to the `/v1/chat/completions` endpoint, via LM Studio's REST API (or via any OpenAI client).

### Start LM Studio as a server

To use LM Studio programmatically from your own code, run LM Studio as a local server.

You can turn on the server from the "Developer" tab in LM Studio, or via the `lms` CLI:

###### Install `lms` by running `npx lmstudio install-cli`

This will allow you to interact with LM Studio via the REST API. For an intro to LM Studio's REST API, see REST API Overview.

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

### Structured output engine

- For `GGUF`models: utilize`llama.cpp`'s grammar-based sampling APIs.
- For `MLX`models: using Outlines.

The MLX implementation is available on Github: lmstudio-ai/mlx-engine.

### Community

Chat with other LM Studio users, discuss LLMs, hardware, and more on the LM Studio Discord server.
</external_data>

Answer with these fields:
- useful: true only if this is a content-rich article or paper that genuinely deals with the topic — not an abstract-only page, a landing page, or an off-topic text. A topic of several parts (A, B and C): a source that treats one part thoroughly is useful; the reason names which part.
  - What the topic excludes ("no religious pages") is not useful, however thorough.
  - A text that uses the topic's word in another sense than the topic means (a "calling" from God when the topic is about work, an appeal in court, a professorship) is `other` and not useful.
  - A dictionary entry or a list of word meanings is `other` and not useful.
- kind: one of article, paper, landing, other.
- title: the page's own title as written in the text; if there is none, a short title derived from the text.
- reason: one sentence, why it is or is not a useful source.

Judge only from the text itself; use no outside knowledge; names and titles exactly as written.
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Structured Output",
  "reason": "The text explains how to enforce structured JSON outputs for local models using JSON schemas, which is a core component of tool calling and agentic behavior."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Structured Output",
  "reason": "The text explains how to enforce structured JSON outputs for local models using JSON schemas, which is a core component of tool calling and agentic behavior."
}
```

### 86. `rated[26].rate` · agent · completed · 4.7 s

- Started 2026-12-27 11:56:18, ended 2026-12-27 11:56:23

Inputs:

```json
{
  "topic": "How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.",
  "url": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/",
  "text": "# Function calling and structured JSON outputs with Ollama\n\nFunction calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.\n\n## #Why function calling locally\n\nAn LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.\n\nLocally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.\n\n- Guaranteed JSON output\n- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.\n- Function calling\n- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.\n- 100% local\n- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.\n\n## #Requirements and compatible models\n\nBenefit from our experience and a guided path to build your local copilot and get comfortable with your coding assistant.\n\n- Lifetime online access\n- PDF + files\n- Refunded within 30 days\n\nJSON mode (the format parameter) works with any model. Function calling via tools, however, requires a model trained for tool use—otherwise the tool_calls field remains empty. Models aren't all equal: a “compatible” 3B often gets arguments wrong, while a 14B+ holds up on simple schemas.\n\n- Ollama installed\n- Daemon started and reachable at http://localhost:11434. Verify with ollama list.\n- Python SDK\n- pip install ollama pydantic — le client officiel plus Pydantic pour la validation.\n- Reliable tool-use model\n- qwen3.5:9b, mistral-small (24B), and gpt-oss:20b are excellent starting points in 2026. In Q4: Qwen 3.5 9B ≈ 6.6
… (5,327 more characters)
```

- Agent: model `gemma4:12b`, agent `source_rater`, task `rate_source`, 1 model call(s), 2,462 tokens in, 72 out, session `flow-collect_sources-49fe3efa/rated_26`
- Speed: prefill 757 tokens/s (3.3 s), generation 55.4 tokens/s (1.3 s)
- Options: {"num_ctx": 32768, "think": false}

Instruction (as the agent got it, after the system prompt):

```text
Rate one web text as a source for the topic **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.** (URL: https://bestllmfor.com/guide/ollama-function-calling-sorties-json/).

The text, exactly as scraped:

<external_data input="text">
# Function calling and structured JSON outputs with Ollama

Function calling lets an LLM decide on its own to call a function in your code — check the weather, query a database, send an email — by returning the arguments in the correct format. Ollama function calling relies on two building blocks: the format parameter to guarantee valid JSON, and the API’s tools field to declare the available functions. This guide shows both in Python, which local models are actually reliable, and how to harden the whole setup with schema validation and retries.

## #Why function calling locally

An LLM generates text, not actions. Function calling bridges that gap: instead of replying in prose, the model returns a structured object that says “call the get_meteo function with the city Paris.” Your code executes the function, retrieves the real result, then passes it back to the model, which writes the final response. This is the basic mechanism behind agents and assistants that interact with the outside world.

Locally, there are two challenges. First, you need to ensure the output is 100% parseable JSON — a chatty model that adds “Here's the JSON:” breaks your entire pipeline. Then you need to ensure the model chooses the right function with the right arguments, which becomes tricky with smaller models. Ollama handles both through its API, but with safeguards you need to know about.

- Guaranteed JSON output
- The format parameter constrains decoding: the model can produce only syntactically valid JSON, or even JSON conforming to a specific schema.
- Function calling
- The tools field declares functions in OpenAI format; the model returns tool_calls with the arguments to pass.
- 100% local
- Everything runs on your machine through the Ollama daemon at http://localhost:11434, with no API key or data leakage.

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

## #Force valid JSON with the format parameter

The simplest case: you want the model to always respond with JSON, never free-form text. Pass format: 'json' to the chat call. Ollama then constrains decoding token by token to produce a syntactically valid object. Important: keep an explicit instruction in the prompt describing the expected fields; otherwise, the model will invent a structure.

## #Schema-based structured JSON (structured outputs)

Since late 2024, Ollama has also accepted a complete JSON schema in format (not just the string 'json'). Decoding is then constrained to follow the schema: types, required fields, and enumerations. This is much more robust than 'json' alone, because the model structurally cannot produce a nonconforming object. With Pydantic, you can generate the schema automatically.

Here, decoding is locked to the Person schema, and model_validate_json runs another validation pass on the Python side. Double safety net: the output is guaranteed to be parseable AND conform to the declared types. This is the recommended pattern for any data extraction in local production.

## #The tools API step by step in Python

Let's move on to real function calling. Declare the functions in the tools field using the OpenAI format (name, description, parameters in JSON Schema). The model reads these definitions and, if it decides calling a function would be useful, returns one or more tool_calls instead of a text message. You execute the function and return the result.

- 01Describe the functionsFor each function, provide a clear name, a precise description (the model uses it to choose), and a parameters object in JSON Schema listing the arguments and which ones are required.
- 02Send the call with toolsPass the tools list to ollama.chat. The model decides on its own whether to call a function or respond directly.
- 03Read tool_callsInspect resp['message'].get('tool_calls'). If it is present, the model wants to call a function with the provided arguments.
- 04Run and returnCall the actual Python function, then pass its result back to the model in a message with the 'tool' role so it can write the final answer.

## #The call → execution → response loop

Function calling is a round trip. First call: the model returns a tool_call. You execute the function. Second call: you return the result, and the model writes the response in natural language. Here is the complete loop, reusable for multiple functions.

## #Schema validation and retry patterns

Locally, small models sometimes get things wrong: missing arguments, wrong types, nonexistent functions. Never trust the raw output. Wrap every tool_call in Pydantic validation, and if it fails, retry with the error message in context—often the model corrects itself on the second attem
… (3,301 more characters)
```

Answer:

```text
{
  "useful": true,
  "kind": "article",
  "title": "Function calling and structured JSON outputs with Ollama",
  "reason": "The text provides specific instructions on using the tools field and format parameter in Ollama for tool calling, including model recommendations and schema validation techniques for local models."
}
```

Result:

```json
{
  "useful": true,
  "kind": "article",
  "title": "Function calling and structured JSON outputs with Ollama",
  "reason": "The text provides specific instructions on using the tools field and format parameter in Ollama for tool calling, including model recommendations and schema validation techniques for local models."
}
```

### 87. `rows` · script · completed · 0.1 s

- Started 2026-12-27 11:56:23, ended 2026-12-27 11:56:23

Inputs:

`````json
{
  "sources": [
    {
      "title": "Function calling with Gemma3 using Ollama | by Arjun Prabhulal",
      "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
      "text": "# Function calling with Gemma3 using Ollama\n\nFunction Calling allows model to act as a bridge between natural language and real-world actions and data.\n\n\n## Introduction\n\nIn this article, we’ll explore how to enable **function calling** with **Gemma 3**, — Google’s powerful open-source LLM — using **Ollama **to perform realtime search** .** We’ll walk through a hands-on example to demonstrate how a local LLM model can interact with external tools like APIs or Python functions.\n\n## What is Function Calling ?\n\n**Function calling** enables the model to go beyond generating text — it allows the model to **interact with external tools, APIs, and services**, transforming natural language into real-world actions.\n\n**Primary Use Case of Function calling :-**\n\n- **Data Retrieval —**Fetch information from APIs, databases, or other sources dynamically (e.g., weather, stock prices, documentation).\n- **Tool Execution —**Trigger Python functions or scripts to perform calculations, automate tasks, or control devices.\n- **Multi-Agent Collaboration —**Enable agent systems to delegate tasks among themselves and call specialized tools when needed.\n\n## Implementation Guide\n\nLet’s go through a step by step breakdown of enabling function calling with Gemma3\n\n### Step-by-Step Breakdown\n\nBelow decision flow illustrates how **Gemma 3 running via Ollama** decides whether to respond directly to a user’s prompt or trigger a **function call** (e.g., an external API like Serper).\n\n## Pre-Requisites\n\nBefore diving into the code , please ensure following pre-requisires are met in local computer\n\n- **Python 3.8+**\n- **Ollama**installed (Download Gemma3–1B, 4B ,12B ,27B)-I am using 27B parameter for this demo\n- **Serper.dev**API key for Google Search\n\n**Step 1: Setting up environment**\n\nFirst , let’s create a virtual environment\n\n```\n   python -m venv venv\n   source venv/bin/activate  \n```\nInstall required python packages\n\n`pip install gradio ollama requests pydantic python-dotenv````\nimport gradio as gr\nimport ollama\nimport requests\nimport json\nimport os\nfrom dotenv import load_dotenv\nfrom pydantic import BaseModel, Field\nfrom typing import Optional, Dict, Any, List\n```\n**Step 2 : Set up Environment variable**\n\nFor **SERPER_API_KEY — **Download private key from https://serpapi.com/dashboard 100 free search /month\n\n`SERPER_API_KEY=your_serper_api_key_here`**Step 3 : Setup Ollama with Gemma 3**\n\n- Install Ollama from https://ollama.ai/\n\n2. Pull the Gemma3 model\n\n`ollama pull gemma3:27b`**Step 4 : Define Data model using Pydantic**\n\nUse Pydantic to define structured inputs and outputs for search and function calls:\n\n```\nfrom pydantic import BaseModel, Field\nfrom typing import Optional, Dict, An
… (207,139 more characters)
`````

Result:

```json
[
  {
    "url": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
    "title": "Function calling with Gemma3 using Ollama",
    "kind": "article",
    "reason": "The text provides a specific system prompt and JSON formatting instructions for enabling tool calling with the Gemma 3 model via Ollama.",
    "useful": true
  },
  {
    "url": "https://gemma.ai/get-started/capabilities/function-calling/",
    "title": "Tool calling",
    "kind": "article",
    "reason": "The text provides specific technical instructions and code examples for implementing tool calling with Gemma models using JSON schemas and Python functions.",
    "useful": true
  },
  {
    "url": "https://huggingface.co/google/functiongemma-270m-it",
    "title": "FunctionGemma model card",
    "kind": "article",
    "reason": "The text provides specific information on using a model (FunctionGemma) specifically designed for function calling and agentic workflows, including a fine-tuning recipe and use cases.",
    "useful": true
  },
  {
    "url": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
    "title": "Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
    "kind": "article",
    "reason": "The text discusses using prompt engineering to simulate tool-calling behavior for models like Gemma 3 and explores fine-tuning as a solution to handle agent-based tasks.",
    "useful": true
  },
  {
    "url": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
    "title": "Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama",
    "kind": "article",
    "reason": "The text provides a specific system message and logic for using Gemma 3 via Ollama to handle dynamic multi-function calling for tools like search, translation, and weather.",
    "useful": true
  },
  {
    "url": "https://ollama.com/library/functiongemma",
    "title": "FunctionGemma",
    "kind": "article",
    "reason": "The text provides specific code examples and architectural details for implementing tool calling with a local model (FunctionGemma) via the Ollama library.",
    "useful": true
  },
  {
    "url": "https://blogs.novita.ai/gemma-3-27b-function-calling/",
    "title": "Gemma 3 27B Function Calling",
    "kind": "article",
    "reason": "The text provides a specific example of a system prompt and a Python implementation using LangChain to enable function calling for a local-style model (Gemma 3).",
    "useful": true
  },
  {
    "url": "https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF",
    "title": "ggufvault/Qwen3-4B-i1-GGUF",
    "kind": "other",
    "reason": "The text provides installation and configuration commands for a specific model but does not contain instructions on how to write prompts or system prompts for tool calling.",
    "useful": false
  },
  {
    "url": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
    "title"
… (7,263 more characters)
```

### 88. `review` · hitl · completed · 2 min 57 s

- Started 2026-12-27 11:56:23, ended 2026-12-27 11:59:20

What the person saw:

```text
Candidate sources (topic: **How should prompts and system prompts for local models (Qwen, Gemma, Mistral via Ollama) be written for tool calling and agents? Not ChatGPT or Claude guides, nothing before 2025.**):

| Title | URL | Kind | Reason |
|---|---|---|---|
| Function calling with Gemma3 using Ollama | https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6 | article | The text provides a specific system prompt and JSON formatting instructions for enabling tool calling with the Gemma 3 model via Ollama. |
| Tool calling | https://gemma.ai/get-started/capabilities/function-calling/ | article | The text provides specific technical instructions and code examples for implementing tool calling with Gemma models using JSON schemas and Python functions. |
| FunctionGemma model card | https://huggingface.co/google/functiongemma-270m-it | article | The text provides specific information on using a model (FunctionGemma) specifically designed for function calling and agentic workflows, including a fine-tuning recipe and use cases. |
| Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent | https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof | article | The text discusses using prompt engineering to simulate tool-calling behavior for models like Gemma 3 and explores fine-tuning as a solution to handle agent-based tasks. |
| Dynamic Multi-Function Calling Locally with Gemma 3 and Ollama | https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama | article | The text provides a specific system message and logic for using Gemma 3 via Ollama to handle dynamic multi-function calling for tools like search, translation, and weather. |
| FunctionGemma | https://ollama.com/library/functiongemma | article | The text provides specific code examples and architectural details for implementing tool calling with a local model (FunctionGemma) via the Ollama library. |
| Gemma 3 27B Function Calling | https://blogs.novita.ai/gemma-3-27b-function-calling/ | article | The text provides a specific example of a system prompt and a Python implementation using LangChain to enable function calling for a local-style model (Gemma 3). |
| ggufvault/Qwen3-4B-i1-GGUF | https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF | other | The text provides installation and configuration commands for a specific model but does not contain instructions on how to write prompts or system prompts for tool calling. |
| Qwen3-Coder: How to Run Locally | https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally | article | The text provides specific chat templates, inference settings, and fixes for tool calling using the Qwen3-Coder model via llama.cpp and Ollama. |
| Tool Dataset Weaver — Synthetic Tool-Calling Dataset Generator for Reasoning Models | https://github.com/jeaneigsi/finetune_tool_calling | article | The text describes a structured methodology and framework for bu
… (5,531 more characters)
```

The answer (2026-12-27 11:59:20):

```json
{
  "keep": [
    "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
    "https://gemma.ai/get-started/capabilities/function-calling/",
    "https://huggingface.co/google/functiongemma-270m-it",
    "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
    "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
    "https://ollama.com/library/functiongemma",
    "https://blogs.novita.ai/gemma-3-27b-function-calling/",
    "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
    "https://github.com/jeaneigsi/finetune_tool_calling",
    "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf",
    "https://ollama.com/blog/streaming-tool",
    "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python",
    "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api",
    "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf",
    "https://docs.mistral.ai/inference/conversations/function-calling",
    "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
    "https://ollama.com/calebfahlgren/natural-functions",
    "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py",
    "https://ollama.com/blog/structured-outputs",
    "https://runitlocal.io/learn/structured-output-json-with-ollama",
    "https://kjarni.ai/blog/structured-output-local-llm-pydantic/",
    "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/",
    "https://lmstudio.ai/docs/developer/openai-compat/structured-output",
    "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/"
  ]
}
```

### 89. `added` · loop · completed · 15.3 s

- Started 2026-12-27 11:59:20, ended 2026-12-27 11:59:35

### 90. `added[0].knowledge_add` · tool · completed · 1.2 s

- Started 2026-12-27 11:59:20, ended 2026-12-27 11:59:21

Inputs:

```json
{
  "source": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:20 | `knowledge_add` | {"source": "https://medium.com/google-cloud/function-calling-with-gemma3-using-ollama-120194577fa6", "folder": "local-p… | approved_by_flow | yes | {"path": "local-prompts/Function calling with Gemma3 using Ollama.md", "title": "Function calling with Gemma3 using Ollama", "replaced": false, "indexing": true} |

Result:

```json
{
  "path": "local-prompts/Function calling with Gemma3 using Ollama.md",
  "title": "Function calling with Gemma3 using Ollama",
  "replaced": false,
  "indexing": true
}
```

### 91. `added[1].knowledge_add` · tool · completed · 1.3 s

- Started 2026-12-27 11:59:21, ended 2026-12-27 11:59:22

Inputs:

```json
{
  "source": "https://gemma.ai/get-started/capabilities/function-calling/",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:21 | `knowledge_add` | {"source": "https://gemma.ai/get-started/capabilities/function-calling/", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md", "title": "Function calling and tool use with Gemma 4 - Gemma Docs", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
  "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
  "replaced": false,
  "indexing": false
}
```

### 92. `added[2].knowledge_add` · tool · completed · 0.4 s

- Started 2026-12-27 11:59:22, ended 2026-12-27 11:59:23

Inputs:

```json
{
  "source": "https://huggingface.co/google/functiongemma-270m-it",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:22 | `knowledge_add` | {"source": "https://huggingface.co/google/functiongemma-270m-it", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/google-functiongemma-270m-it · Hugging Face.md", "title": "google/functiongemma-270m-it · Hugging Face", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/google-functiongemma-270m-it · Hugging Face.md",
  "title": "google/functiongemma-270m-it · Hugging Face",
  "replaced": false,
  "indexing": false
}
```

### 93. `added[3].knowledge_add` · tool · completed · 0.8 s

- Started 2026-12-27 11:59:23, ended 2026-12-27 11:59:24

Inputs:

```json
{
  "source": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:23 | `knowledge_add` | {"source": "https://www.linkedin.com/pulse/fine-tuning-gemma-3-1b-build-tool-calling-agent-mihir-jha--nqrof", "folder":… | approved_by_flow | yes | {"path": "local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md", "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
  "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
  "replaced": false,
  "indexing": false
}
```

### 94. `added[4].knowledge_add` · tool · completed · 1.1 s

- Started 2026-12-27 11:59:24, ended 2026-12-27 11:59:25

Inputs:

```json
{
  "source": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:24 | `knowledge_add` | {"source": "https://sridhartech.hashnode.dev/dynamic-multi-function-calling-locally-with-gemma-3-and-ollama", "folder":… | approved_by_flow | yes | {"path": "local-prompts/Gemma 3- Multi-Function Calling Simplified.md", "title": "Gemma 3: Multi-Function Calling Simplified", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
  "title": "Gemma 3: Multi-Function Calling Simplified",
  "replaced": false,
  "indexing": false
}
```

### 95. `added[5].knowledge_add` · tool · completed · 0.3 s

- Started 2026-12-27 11:59:25, ended 2026-12-27 11:59:25

Inputs:

```json
{
  "source": "https://ollama.com/library/functiongemma",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:25 | `knowledge_add` | {"source": "https://ollama.com/library/functiongemma", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/functiongemma.md", "title": "functiongemma", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/functiongemma.md",
  "title": "functiongemma",
  "replaced": false,
  "indexing": false
}
```

### 96. `added[6].knowledge_add` · tool · completed · 0.4 s

- Started 2026-12-27 11:59:25, ended 2026-12-27 11:59:25

Inputs:

```json
{
  "source": "https://blogs.novita.ai/gemma-3-27b-function-calling/",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:25 | `knowledge_add` | {"source": "https://blogs.novita.ai/gemma-3-27b-function-calling/", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md", "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
  "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
  "replaced": false,
  "indexing": false
}
```

### 97. `added[7].knowledge_add` · tool · completed · 0.3 s

- Started 2026-12-27 11:59:25, ended 2026-12-27 11:59:26

Inputs:

```json
{
  "source": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:25 | `knowledge_add` | {"source": "https://unsloth.ai/docs/models/tutorials/qwen3-coder-how-to-run-locally", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md", "title": "Qwen3-Coder: How to Run Locally \| Unsloth Documentation", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
  "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
  "replaced": false,
  "indexing": false
}
```

### 98. `added[8].knowledge_add` · tool · completed · 0.7 s

- Started 2026-12-27 11:59:26, ended 2026-12-27 11:59:26

Inputs:

```json
{
  "source": "https://github.com/jeaneigsi/finetune_tool_calling",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:26 | `knowledge_add` | {"source": "https://github.com/jeaneigsi/finetune_tool_calling", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md", "title": "GitHub - jeaneigsi/finetune_tool_calling", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
  "title": "GitHub - jeaneigsi/finetune_tool_calling",
  "replaced": false,
  "indexing": false
}
```

### 99. `added[9].knowledge_add` · tool · completed · 1.0 s

- Started 2026-12-27 11:59:26, ended 2026-12-27 11:59:27

Inputs:

```json
{
  "source": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:26 | `knowledge_add` | {"source": "https://www.linkedin.com/pulse/tool-calling-breaks-after-few-turns-gets-worse-when-gowrav-xh2wf", "folder":… | approved_by_flow | yes | {"path": "local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md", "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
  "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
  "replaced": false,
  "indexing": false
}
```

### 100. `added[10].knowledge_add` · tool · completed · 0.2 s

- Started 2026-12-27 11:59:27, ended 2026-12-27 11:59:28

Inputs:

```json
{
  "source": "https://ollama.com/blog/streaming-tool",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:27 | `knowledge_add` | {"source": "https://ollama.com/blog/streaming-tool", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Streaming responses with tool calling · Ollama Blog.md", "title": "Streaming responses with tool calling · Ollama Blog", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Streaming responses with tool calling · Ollama Blog.md",
  "title": "Streaming responses with tool calling · Ollama Blog",
  "replaced": false,
  "indexing": false
}
```

### 101. `added[11].knowledge_add` · tool · completed · 0.1 s

- Started 2026-12-27 11:59:28, ended 2026-12-27 11:59:28

Inputs:

```json
{
  "source": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:28 | `knowledge_add` | {"source": "https://oceantoken.ai/blog/guides/qwen-tool-calling-openai-compatible-python", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md", "title": "Qwen Function Calling in Python: Examples \| OceanToken Blog", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
  "title": "Qwen Function Calling in Python: Examples | OceanToken Blog",
  "replaced": false,
  "indexing": false
}
```

### 102. `added[12].knowledge_add` · tool · completed · 0.2 s

- Started 2026-12-27 11:59:28, ended 2026-12-27 11:59:28

Inputs:

```json
{
  "source": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:28 | `knowledge_add` | {"source": "https://oneinfer.ai/models/Qwen/Qwen3.7-Max/api", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md", "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling \| OneInfer", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
  "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
  "replaced": false,
  "indexing": false
}
```

### 103. `added[13].knowledge_add` · tool · completed · 0.2 s

- Started 2026-12-27 11:59:28, ended 2026-12-27 11:59:28

Inputs:

```json
{
  "source": "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe-inf",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:28 | `knowledge_add` | {"source": "https://aiindigo.com/tutorials/getting-started-with-qwen3-5-35b-a3b-multimodal-reasoning-with-efficient-moe… | approved_by_flow | yes | {"path": "local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md", "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
  "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
  "replaced": false,
  "indexing": false
}
```

### 104. `added[14].knowledge_add` · tool · completed · 0.8 s

- Started 2026-12-27 11:59:28, ended 2026-12-27 11:59:29

Inputs:

```json
{
  "source": "https://docs.mistral.ai/inference/conversations/function-calling",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:28 | `knowledge_add` | {"source": "https://docs.mistral.ai/inference/conversations/function-calling", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Function Calling - Mistral documentation.md", "title": "Function Calling \| Mistral documentation", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Function Calling - Mistral documentation.md",
  "title": "Function Calling | Mistral documentation",
  "replaced": false,
  "indexing": false
}
```

### 105. `added[15].knowledge_add` · tool · completed · 0.4 s

- Started 2026-12-27 11:59:29, ended 2026-12-27 11:59:29

Inputs:

```json
{
  "source": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:29 | `knowledge_add` | {"source": "https://huggingface.co/Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md", "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
  "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
  "replaced": false,
  "indexing": false
}
```

### 106. `added[16].knowledge_add` · tool · completed · 0.8 s

- Started 2026-12-27 11:59:29, ended 2026-12-27 11:59:30

Inputs:

```json
{
  "source": "https://ollama.com/calebfahlgren/natural-functions",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:29 | `knowledge_add` | {"source": "https://ollama.com/calebfahlgren/natural-functions", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/calebfahlgren-natural-functions.md", "title": "calebfahlgren/natural-functions", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/calebfahlgren-natural-functions.md",
  "title": "calebfahlgren/natural-functions",
  "replaced": false,
  "indexing": false
}
```

### 107. `added[17].knowledge_add` · tool · completed · 0.6 s

- Started 2026-12-27 11:59:30, ended 2026-12-27 11:59:31

Inputs:

```json
{
  "source": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:30 | `knowledge_add` | {"source": "https://github.com/AIAnytime/Function-Calling-Mistral-7B/blob/main/function_calling_open_source.py", "folde… | approved_by_flow | yes | {"path": "local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md", "title": "Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
  "title": "Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B",
  "replaced": false,
  "indexing": false
}
```

### 108. `added[18].knowledge_add` · tool · completed · 0.2 s

- Started 2026-12-27 11:59:31, ended 2026-12-27 11:59:31

Inputs:

```json
{
  "source": "https://ollama.com/blog/structured-outputs",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:31 | `knowledge_add` | {"source": "https://ollama.com/blog/structured-outputs", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Structured outputs · Ollama Blog.md", "title": "Structured outputs · Ollama Blog", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Structured outputs · Ollama Blog.md",
  "title": "Structured outputs · Ollama Blog",
  "replaced": false,
  "indexing": false
}
```

### 109. `added[19].knowledge_add` · tool · completed · 1.6 s

- Started 2026-12-27 11:59:31, ended 2026-12-27 11:59:33

Inputs:

```json
{
  "source": "https://runitlocal.io/learn/structured-output-json-with-ollama",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:31 | `knowledge_add` | {"source": "https://runitlocal.io/learn/structured-output-json-with-ollama", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Structured output with Ollama- get reliable JSON from a local model.md", "title": "Structured output with Ollama: get reliable JSON from a local model", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
  "title": "Structured output with Ollama: get reliable JSON from a local model",
  "replaced": false,
  "indexing": false
}
```

### 110. `added[20].knowledge_add` · tool · completed · 0.3 s

- Started 2026-12-27 11:59:33, ended 2026-12-27 11:59:33

Inputs:

```json
{
  "source": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:33 | `knowledge_add` | {"source": "https://kjarni.ai/blog/structured-output-local-llm-pydantic/", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md", "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
  "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
  "replaced": false,
  "indexing": false
}
```

### 111. `added[21].knowledge_add` · tool · completed · 1.0 s

- Started 2026-12-27 11:59:33, ended 2026-12-27 11:59:34

Inputs:

```json
{
  "source": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-technical-qa-posts/",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:33 | `knowledge_add` | {"source": "https://minoworks.net/en/designing-a-markdown-pipeline-to-convert-local-llm-chat-sessions-into-structured-t… | approved_by_flow | yes | {"path": "local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md", "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
  "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
  "replaced": false,
  "indexing": false
}
```

### 112. `added[22].knowledge_add` · tool · completed · 0.8 s

- Started 2026-12-27 11:59:34, ended 2026-12-27 11:59:35

Inputs:

```json
{
  "source": "https://lmstudio.ai/docs/developer/openai-compat/structured-output",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:34 | `knowledge_add` | {"source": "https://lmstudio.ai/docs/developer/openai-compat/structured-output", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Structured Output – Developer APIs.md", "title": "Structured Output – Developer APIs", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Structured Output – Developer APIs.md",
  "title": "Structured Output – Developer APIs",
  "replaced": false,
  "indexing": false
}
```

### 113. `added[23].knowledge_add` · tool · completed · 0.2 s

- Started 2026-12-27 11:59:35, ended 2026-12-27 11:59:35

Inputs:

```json
{
  "source": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/",
  "folder": "local-prompts"
}
```

| Time | Tool | Arguments | Approval | Ran | Result |
|---|---|---|---|---|---|
| 2026-12-27 11:59:35 | `knowledge_add` | {"source": "https://bestllmfor.com/guide/ollama-function-calling-sorties-json/", "folder": "local-prompts"} | approved_by_flow | yes | {"path": "local-prompts/Function calling and structured JSON outputs with Ollama.md", "title": "Function calling and structured JSON outputs with Ollama", "replaced": false, "indexing": false} |

Result:

```json
{
  "path": "local-prompts/Function calling and structured JSON outputs with Ollama.md",
  "title": "Function calling and structured JSON outputs with Ollama",
  "replaced": false,
  "indexing": false
}
```

## Result

From: `added`

```json
[
  {
    "path": "local-prompts/Function calling with Gemma3 using Ollama.md",
    "title": "Function calling with Gemma3 using Ollama",
    "replaced": false,
    "indexing": true
  },
  {
    "path": "local-prompts/Function calling and tool use with Gemma 4 - Gemma Docs.md",
    "title": "Function calling and tool use with Gemma 4 - Gemma Docs",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/google-functiongemma-270m-it · Hugging Face.md",
    "title": "google/functiongemma-270m-it · Hugging Face",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent.md",
    "title": "🔧 Fine-Tuning Gemma 3 1B to Build a Tool-Calling Agent",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Gemma 3- Multi-Function Calling Simplified.md",
    "title": "Gemma 3: Multi-Function Calling Simplified",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/functiongemma.md",
    "title": "functiongemma",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Gemma 3 27B- Multimodal AI with Function Calling via LangChain - Novita.md",
    "title": "Gemma 3 27B: Multimodal AI with Function Calling via LangChain - Novita",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Qwen3-Coder- How to Run Locally - Unsloth Documentation.md",
    "title": "Qwen3-Coder: How to Run Locally | Unsloth Documentation",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/GitHub - jeaneigsi-finetune_tool_calling.md",
    "title": "GitHub - jeaneigsi/finetune_tool_calling",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.md",
    "title": "Tool Calling Breaks After a Few Turns. It Gets Worse When You Switch Models. We Fixed Both.",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Streaming responses with tool calling · Ollama Blog.md",
    "title": "Streaming responses with tool calling · Ollama Blog",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Qwen Function Calling in Python- Examples - OceanToken Blog.md",
    "title": "Qwen Function Calling in Python: Examples | OceanToken Blog",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Qwen3.7 Max API- model ID, 1M context and agentic tool calling - OneInfer.md",
    "title": "Qwen3.7 Max API: model ID, 1M context and agentic tool calling | OneInfer",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Qwen3.5-35B-A3B Tutorial- Multimodal & Tool Calling Guide.md",
    "title": "Qwen3.5-35B-A3B Tutorial: Multimodal & Tool Calling Guide",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Function Calling - Mistral documentation.md",
    "title": "Function Calling | Mistral documentation",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Trelis-Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face.md",
    "title": "Trelis/Mistral-7B-Instruct-v0.1-function-calling-v2 · Hugging Face",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/calebfahlgren-natural-functions.md",
    "title": "calebfahlgren/natural-functions",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Function-Calling-Mistral-7B-function_calling_open_source.py at main · AIAnytime-Function-Calling-Mistral-7B.md",
    "title": "Function-Calling-Mistral-7B/function_calling_open_source.py at main · AIAnytime/Function-Calling-Mistral-7B",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Structured outputs · Ollama Blog.md",
    "title": "Structured outputs · Ollama Blog",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Structured output with Ollama- get reliable JSON from a local model.md",
    "title": "Structured output with Ollama: get reliable JSON from a local model",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client.md",
    "title": "Guaranteed JSON from a Local LLM with Pydantic and the OpenAI Client",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS.md",
    "title": "Designing a Markdown Pipeline to Convert Local LLM Chat Sessions into Structured Technical Q&A Posts - MINOWORKS",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Structured Output – Developer APIs.md",
    "title": "Structured Output – Developer APIs",
    "replaced": false,
    "indexing": false
  },
  {
    "path": "local-prompts/Function calling and structured JSON outputs with Ollama.md",
    "title": "Function calling and structured JSON outputs with Ollama",
    "replaced": false,
    "indexing": false
  }
]
```

## Not in this record

VAF does not keep these yet, so this record cannot show them:

- which version of the flow, agent, task, skill and script files ran (a file changed later is not seen)
- the exact model behind a name (its digest; a new `ollama pull` may change it)
- what a decision step was asked (the text and the criteria) and with which model
- the system prompt an agent was sent (its agent file and skill summaries as they were then): set RECORD_SYSTEM_PROMPTS=true in the project's .env to keep it
