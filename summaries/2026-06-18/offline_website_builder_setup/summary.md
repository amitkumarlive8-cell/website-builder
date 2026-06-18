# Session Summary

Date:
2026-06-18

Task:
Offline Website Builder Initial Setup

Goal:
Build a modular offline-first website builder capable of using multiple local models and future cloud models.

Completed:

* Downloaded TinyLlama-1.1B-Chat-v1.0 from Hugging Face.
* Installed Git and Git LFS.
* Created Python virtual environment.
* Installed Transformers and PyTorch.
* Successfully loaded TinyLlama locally.
* Generated first test response.
* Created modular project architecture.

Folders Created:

* app
* prompts
* specs
* memory
* knowledge
* context
* rules
* permission
* planner
* lessons
* analytics
* telemetry
* vocabulary
* vectorstore
* generated
* logs
* tests
* config

Architecture Decisions:

* Prompts stored outside code.
* Knowledge separated from memory.
* Rules separated from code.
* Future RAG support planned.
* Future multi-model routing planned.
* Performance tracking planned.
* Keyword-first context strategy planned.

Future Models:

* TinyLlama (planner/specs)
* Qwen (coding)
* Gemma (review)
* Mistral (optional)

Current Status:

TinyLlama is running locally and project structure is ready for implementation.

Next Step:

Move test.py logic into:

* app/llm/model_loader.py
* app/llm/inference.py
* app/agents/spec_agent.py

Then generate:
specs/requirement.md

Key Learnings:

* TinyLlama works on 8GB RAM.
* Prompt files should not be hardcoded.
* Folder-level documentation improves maintainability.
* Governance, permissions, lessons, and analytics should be first-class modules.
