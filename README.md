# Document Narrative Agent

A Python-based document processing agent designed to ingest text-based documents and generate clear, structured narratives through a deterministic and explainable summarization pipeline.
The project focuses on robust architecture, offline execution, and auditability, while remaining ready for optional integration with Large Language Model (LLM) providers.


## Overview

This project implements a Copilot-style document agent in Python.
It accepts one or more documents as input, extracts and normalizes their textual content, and produces a structured narrative summary for each document.
The default summarization engine is deterministic and extractive, designed to be fully offline, transparent, and cost-free.
An optional provider-based summarization mode (e.g. OpenAI) is also designed and documented, but intentionally disabled by default.


## Key Features

- Multi-file processing (one summary per input file)
- Supported document formats:
  - `.txt`
  - `.pdf`
  - `.docx`
- Deterministic and explainable summarization (default mode)
- No external APIs required
- Provider-based LLM mode (disabled by default)
- Modular and extensible architecture
- Defensive error handling with graceful fallbacks


## Architecture

The project follows a modular, layered architecture with a clear separation of concerns.

```text
app.py
├── core/        # Conversation state, startup logic, identifiers
├── parsers/     # TXT / PDF / DOCX text extraction
├── services/    # Summarization engines (deterministic / provider)
├── providers/   # Prompt templates and provider-specific logic
├── config/      # Agent and runtime configuration
└── intento/     # High-level intents and orchestration logic

Each module has a single responsibility and can be independently extended or replaced without impacting the rest of the system.


## Summarization Modes

### Deterministic Mode (default)

The default summarization engine is fully deterministic and operates offline.

Key characteristics:
- Extractive summarization (no paraphrasing)
- Keyword-driven sentence selection
- Deduplication and information diversity constraints
- Structured Markdown output
- No hallucinations
- Fully explainable and repeatable behavior

This mode is intended for regulated or audit-sensitive environments, baseline analyses, and cost-free execution.

### Provider-Based Mode (disabled)

A provider-based summarization mode (e.g. OpenAI) is architecturally supported but intentionally disabled.

The project includes:
- A provider interface abstraction
- A stub OpenAI-based implementation
- A fully defined, domain-agnostic prompt template

The actual provider invocation is disabled by default to avoid external costs and dependencies.


## Prompt Design (Provider Mode)

Even though the provider mode is disabled, a generic prompt template is already implemented.

The prompt is designed to:
- Produce structured and neutral summaries
- Avoid inventing information
- Respect missing or incomplete data
- Return a predictable Markdown structure

Prompt logic is fully decoupled from provider implementation.


## Usage

Run the agent directly from the command line:
```bash
python app.py path/to/document.txt
```
Multiple documents can be processed at once:
```bash
python app.py file1.pdf file2.docx
```

## Exemple Output

### Summary — example_document.pdf

#### Summary
The analyzed document mainly addresses the following themes: corporate roles, participations, official records.

#### Key Points
- No active or ceased corporate roles are reported.
- No participations in public entities are indicated.
- The document reports no relevant evidences.

#### Relevant Extracts
- "No corporate roles or qualifications are reported."
- "No participations have been identified."

#### Methodological Note
This summary was generated using a deterministic extractive algorithm and does not introduce information not present in the original document.


## Naming Convention Note
 
The codebase uses Italian naming for functions and variables.
This choice reflects the original document-processing context and preserves domain clarity.
All architectural decisions, behavior, and usage instructions are fully documented in English.


## Disclaimer

- No external APIs are called in the default configuration.
- No personal or sensitive data is included in this repository.
- Example inputs and outputs are provided for demonstration purposes only.