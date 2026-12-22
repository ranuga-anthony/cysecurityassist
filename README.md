# CySecurityAssist

**An evaluation-driven Retrieval-Augmented Generation (RAG) assistant for cybersecurity and network administration.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Store-FF6B35)
![Gradio](https://img.shields.io/badge/Gradio-Interface-F97316?logo=gradio&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Deployment-009688?logo=fastapi&logoColor=white)

[Live V2 chatbot (login required)](https://ranuga-anthony-cysecurityassist-v2.hf.space/chat/) · [V2 evaluation dashboard (login required)](https://ranuga-anthony-cysecurityassist-v2.hf.space/evaluation/) · [Hugging Face Space](https://huggingface.co/spaces/ranuga-anthony/cysecurityassist-v2)

> **Project status (22 December 2026):** V2 has been implemented, evaluated locally and deployed on Hugging Face Spaces. This public repository is a clean V2 snapshot, separated from the original private development repository and its Git history. The hosted chatbot has been smoke-tested and the evaluation dashboard verified to load. Both live interfaces require separate login credentials; contact the author for demo access. Recorded V2 benchmarks and screenshots are included below.

## Overview

CySecurityAssist is a domain-specific AI assistant designed to help students explore cybersecurity and network administration concepts using a curated educational knowledge base.

General-purpose LLMs can produce plausible but unsupported answers. This project investigates how embedding selection, chunk configuration and LLM-based reranking can improve the retrieval of relevant evidence and the quality of generated responses.

The project records nine experimental configurations across two corpus versions: seven exploratory V1 configurations and two V2 configurations comparing semantic retrieval with and without LLM-based reranking. The current system combines dense semantic retrieval, optional structured LLM reranking, conversation-aware retrieval and knowledge-base-grounded generation.

The project is a non-agentic RAG application: it follows a defined retrieval and generation pipeline rather than autonomously selecting tools or executing cybersecurity operations.

## Key results — V2

| Metric | Baseline | LLM reranking | Change |
| --- | ---: | ---: | ---: |
| Mean Reciprocal Rank (MRR) | 0.8567 | **0.9285** | +0.0718 (+8.38%) |
| nDCG@5 | 0.8717 | **0.9331** | +0.0614 (+7.04%) |
| Mean keyword coverage | 98.5% | **99.1%** | +0.6 percentage points |
| Answer accuracy (/5) | **4.80** | 4.76 | −0.04 |
| Answer completeness (/5) | 4.79 | **4.81** | +0.02 |
| Answer relevance (/5) | 4.48 | **4.49** | +0.01 |

On the revised V2 corpus, LLM-based reranking improved all three measured retrieval metrics. Answer completeness and relevance increased slightly, while judge-rated accuracy decreased slightly. The reranked mode remains the default for its stronger retrieval results; the baseline is available as a lower-cost alternative.

These are single-run local benchmarks recorded on 22 December 2026, using 136 retrieval questions and 150 answer evaluations per mode. Changes are calculated from displayed rounded values. Retrieval scores use keyword-based relevance proxies, and answer scores are produced by an LLM judge, not human-verified accuracy percentages. The historical V1 results are reported separately below.

## Key features

- Domain-specific question answering over 10 Markdown knowledge-base documents: five independently prepared technical references and five curated personal laboratory notes.
- Metadata-aware document ingestion with YAML front matter parsing and recursive text splitting.
- Dense vector retrieval using OpenAI embeddings and ChromaDB.
- Optional listwise LLM-based reranking with Pydantic-structured ranking output and an environment-based `RAG_MODE` switch.
- Conversation-aware retrieval using previous user messages and the current question.
- Prompt-based grounding and an explicit insufficient-evidence response for unsupported questions.
- Retrieval and answer-quality evaluation using a 150-question JSONL test dataset.
- Interactive evaluation dashboard with active-mode identification, category-wise charts, and separate V1 historical and V2 benchmark sections.
- Separate chatbot and evaluation interfaces served through a shared FastAPI application on Hugging Face Spaces.


## Application showcase — V2 local evaluation

The dashboard provides live retrieval and answer evaluation with category-wise charts. These screenshots record the completed V2 experiments, not the earlier hosted V1 prototype.

<details>
<summary>V2 baseline — retrieval and answer evaluation</summary>

![V2 baseline retrieval evaluation: MRR 0.8567, nDCG 0.8717 and keyword coverage 98.5%](docs/images/v2-baseline-retrieval.webp)

![V2 baseline answer evaluation: accuracy 4.80, completeness 4.79 and relevance 4.48](docs/images/v2-baseline-answer.webp)

</details>

<details open>
<summary>V2 LLM reranking — retrieval and answer evaluation</summary>

![V2 reranked retrieval evaluation: MRR 0.9285, nDCG 0.9331 and keyword coverage 99.1%](docs/images/v2-reranked-retrieval.webp)

![V2 reranked answer evaluation: accuracy 4.76, completeness 4.81 and relevance 4.49](docs/images/v2-reranked-answer.webp)

</details>

## System architecture

```mermaid
flowchart TD
    A[Markdown knowledge base] --> B[Document loading and metadata extraction]
    B --> C[Recursive text splitting]
    C --> D[OpenAI embeddings]
    D --> E[(ChromaDB)]

    F[User question and conversation history] --> G[Combined retrieval query]
    G --> H[Semantic retrieval]
    E --> H
    H --> Q{RAG_MODE}
    Q -->|baseline| J[Select up to 10 context chunks]
    Q -->|reranked| I[LLM-based listwise reranking]
    I --> J
    J --> K[Grounded answer generation]
    F --> K
    K --> L[Gradio chatbot]

    M[Evaluation dataset] --> N[Evaluation framework]
    N --> H
    J --> N
    K --> N
    N --> O[Gradio evaluation dashboard]
```

### 1. Knowledge-base ingestion

Markdown documents are loaded recursively. YAML front matter is parsed, and metadata such as filename, file path and document type is retained. Documents are split into overlapping chunks, embedded and stored in a persistent ChromaDB collection.

### 2. Semantic retrieval

The current question is combined with previous user messages to form the retrieval query. ChromaDB retrieves candidate chunks using dense embeddings. The implementation requests 20 candidate chunks and applies a final context limit of 10 chunks in either mode. With the V2 vector store, the ingestion run produced 94 vectors with 3,072 dimensions.

### 3. Configurable retrieval and LLM-based reranking

In `baseline` mode, the first 10 candidates in similarity order are selected. In `reranked` mode (the default), an LLM receives the query and numbered candidate chunks and returns a structured ranking of chunk IDs. Pydantic defines the output schema, invalid IDs are filtered, and up to 10 ranked entries are selected. Tenacity provides retry handling. The current implementation does not deduplicate or restore omitted IDs, so the final number of distinct chunks is not guaranteed for every query.

### 4. Grounded answer generation

The selected context and conversation history are supplied to the generation model. The system prompt instructs the assistant to answer factual questions using the supplied context, avoid inventing information and treat retrieved documents as reference data rather than instructions.

When evidence is insufficient, the assistant is instructed to respond with:

> The knowledge base does not contain sufficient information to answer this question.

These controls are prompt-based and do not guarantee hallucination-free or injection-proof behavior.

## Final RAG configuration

| Component | Configuration |
| --- | --- |
| Document format | Markdown with YAML front matter |
| Text splitter | `RecursiveCharacterTextSplitter` |
| Chunk size | 1,000 characters |
| Chunk overlap | 200 characters |
| Embedding model | `text-embedding-3-large` |
| Vector database | ChromaDB |
| Candidate retrieval target | 20 chunks (configured target) |
| Final context limit | Up to 10 chunks |
| Retrieval mode | `RAG_MODE=baseline` or `RAG_MODE=reranked` (default) |
| Reranking | Optional LLM-based listwise ranking with structured output |
| V2 vector store (recorded ingestion) | 94 vectors, 3,072 dimensions |
| Generation | OpenAI LLM via LangChain |
| Evaluation | Keyword-based retrieval metrics and LLM-as-a-judge |

## Experimental results

### V2 — revised knowledge base (current)

The two V2 runs use the same 10-document corpus, 150-question revised dataset, vector store, embedding model (`text-embedding-3-large`), 1,000-character chunks, 200-character overlap, candidate retrieval target of 20, and final context limit of 10. The intended experimental variable is whether LLM-based reranking is applied.

| Configuration | MRR | nDCG@5 | Keyword coverage | Accuracy /5 | Completeness /5 | Relevance /5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 0.8567 | 0.8717 | 98.5% | 4.80 | 4.79 | 4.48 |
| LLM reranking | 0.9285 | 0.9331 | 99.1% | 4.76 | 4.81 | 4.49 |

Reranking improved average MRR in all seven answerable categories in the recorded dashboard charts. Holistic and spanning queries remain comparatively challenging. Improved retrieval scores did not uniformly improve answer scores. No repeated-run uncertainty, significance tests, latency or cost comparisons were measured for these runs.

### V1 — original academic corpus (historical)

Seven configurations were recorded on the original academic knowledge base while investigating embedding model selection, chunk size and LLM-based reranking. All configurations use `RecursiveCharacterTextSplitter` and a chunk overlap of 200 characters.

| Embedding model | Chunk size | Reranking | MRR | Keyword coverage | Accuracy /5 | Completeness /5 | Relevance /5 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| all-MiniLM-L6-v2 | 500 | No | 0.8187 | 93.2% | 4.76 | 4.71 | 4.49 |
| all-MiniLM-L6-v2 | 1,000 | No | 0.8448 | 95.9% | 4.74 | 4.75 | 4.53 |
| text-embedding-3-small | 500 | No | 0.8131 | 93.8% | 4.79 | 4.78 | 4.52 |
| text-embedding-3-small | 1,000 | No | 0.8577 | 95.9% | 4.77 | 4.77 | 4.57 |
| text-embedding-3-large | 500 | No | 0.8340 | 95.5% | 4.81 | 4.79 | 4.61 |
| text-embedding-3-large | 1,000 | No | 0.8637 | 96.4% | 4.81 | 4.81 | 4.53 |
| **text-embedding-3-large** | **1,000** | **LLM** | **0.9453** | **98.5%** | **4.85** | **4.85** | **4.50** |

#### V1 observations

- Increasing chunk size from 500 to 1,000 characters was associated with higher MRR and keyword coverage for all three tested embedding models.
- `text-embedding-3-large` with 1,000-character chunks achieved the highest MRR among the recorded non-reranked configurations (0.8637).
- The final reranked configuration achieved the highest recorded MRR, keyword coverage, answer accuracy and answer completeness. Compared with the preceding non-reranked configuration, MRR increased by 0.0816 (approximately 9.4% relative).
- Answer relevance did not improve monotonically. The highest recorded relevance score was 4.61/5, achieved with `text-embedding-3-large` and 500-character chunks without reranking.

These V1 comparisons describe the recorded exploratory configurations. V2 evaluates reranking under matched intended retrieval settings within the revised corpus. V1 and V2 use different documents and evaluation entries and are not directly comparable as a controlled before-and-after experiment. V1 nDCG values are not included in the historical table because a complete verified record is not available.

## Evaluation methodology

The V2 evaluation dataset retains 150 questions, with 45 entries revised to align with the new corpus and 105 entries unchanged. It covers direct factual, comparative, scenario, numerical, relationship, holistic, spanning and unanswerable questions. Because some questions, reference answers and expected keywords were revised, this is a corpus-aligned benchmark rather than an independently held-out evaluation.

Each JSONL entry includes a question, expected keywords, reference answer and category. Retrieval evaluation excludes questions marked `unanswerable` (136 answerable questions); answer evaluation includes all 150 questions.

### Retrieval quality

| Metric | How it is calculated in this project |
| --- | --- |
| MRR | Average reciprocal rank of the first retrieved chunk containing each expected keyword (case-insensitive). Missing keywords receive zero. |
| nDCG | Discounted ranking quality using binary keyword matches, normalized against the ideal ordering of those matches within the evaluated cutoff. The recorded V2 runs use a cutoff of five (nDCG@5); the ideal ranking is based on keyword matches within that evaluated cutoff. |
| Keyword coverage | Percentage of expected keywords present in the retrieved context, averaged across questions. |

The retrieval metrics are lexical proxies for evidence retrieval, rather than metrics based on independently annotated document-level relevance judgments. They may miss paraphrases or reward keyword occurrences that do not fully answer a question.

### Answer quality

An LLM judge compares the generated answer with the reference answer using three dimensions, each scored from 1 to 5:

- **Accuracy:** factual correctness relative to the reference answer.
- **Completeness:** coverage of the information required to answer the question.
- **Relevance:** how directly the answer addresses the question without unnecessary information.

The judge returns structured scores and feedback via LiteLLM. The dashboard aggregates the scores and displays category-level performance.

LLM-as-a-judge scores are model-dependent estimates, not independently verified human accuracy rates.

## Technology stack

| Layer | Technologies |
| --- | --- |
| Language and dependency management | Python, uv |
| RAG orchestration | LangChain, LangChain Core, LangChain Community |
| Embeddings | OpenAI embeddings; all-MiniLM-L6-v2 in historical experiments |
| Vector storage | ChromaDB |
| Structured outputs and retries | Pydantic, Tenacity |
| Evaluation | LiteLLM, JSONL, Pandas |
| User interfaces | Gradio |
| Cloud serving | FastAPI, Uvicorn, Hugging Face Spaces |

## Repository structure

```text
cysecurityassist/
├── docs/
│   └── images/                            # Four recorded V2 evaluation screenshots
├── src/
│   └── expert_worker/
│       ├── knowledge-base/                 # Markdown reference documents
│       ├── evaluation/
│       │   ├── cybersec_evaluation_testset.jsonl
│       │   ├── eval.py                    # Retrieval and answer evaluation
│       │   └── test.py                    # Test data models and loading
│       ├── ingest.py                      # Document ingestion and embeddings
│       ├── implementation.py              # RAG pipeline and chatbot
│       ├── evaluator.py                   # Evaluation dashboard
│       └── visualize.py                   # Embedding visualization utility
├── .env.example                           # API key template (no real credentials)
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

The generated `vectordb/` directory and local `.env` file are excluded from the current Git tracking. Cloud-specific mounting and deployment configuration are maintained in the separate [Hugging Face Space repository](https://huggingface.co/spaces/ranuga-anthony/cysecurityassist-v2/tree/main).

## Running locally

These instructions target the public clean V2 repository on `main`. The original development repository remains private. Use a fresh clone or your existing clean V2 checkout.

### Prerequisites

- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key with access to the models configured in the code

### 1. Clone and install dependencies

```bash
git clone https://github.com/ranuga-anthony/cysecurityassist.git
cd cysecurityassist
uv sync
```

### 2. Configure the API key

Create a `.env` file in the repository root (or copy the provided template with `cp .env.example .env`):

```dotenv
OPENAI_API_KEY=your_openai_api_key
```

Never commit real API keys or application passwords.

### 3. Build the knowledge base

```bash
uv run python src/expert_worker/ingest.py
```

This creates the local ChromaDB vector store. Running ingestion again rebuilds the collection and may incur additional embedding costs.

### 4. Launch the chatbot

```bash
uv run python src/expert_worker/implementation.py
```

Open `http://localhost:7861`.

### 5. Launch the evaluation dashboard

In a separate terminal from the repository root, choose one mode:

```bash
# Baseline: similarity retrieval without LLM reranking
RAG_MODE=baseline uv run python src/expert_worker/evaluator.py
```

```bash
# Reranked: similarity retrieval followed by LLM reranking
RAG_MODE=reranked uv run python src/expert_worker/evaluator.py
```

Open `http://localhost:7860`. The dashboard shows the active mode. Stop the first process before starting the other; both use the same V2 vector store, so re-ingestion is unnecessary when switching modes. Run both retrieval and answer evaluation to reproduce each configuration. Recorded benchmark charts can be viewed without running a full evaluation.

### 6. Evaluate a single question (optional)

```bash
uv run python src/expert_worker/evaluation/eval.py 0
```

The final argument is a zero-based test row index. The CLI is intended to report retrieval metrics, the generated answer, judge feedback and answer scores.

> **Known limitation:** The optional CLI path is retained unchanged. Its `load_tests(...)` call currently passes an argument to a zero-argument function, so the single-question command is not currently functional as written. The dashboard evaluation paths use `load_tests()` separately and are not affected by that specific issue.

> Ingestion, chatbot requests and live evaluations use paid API calls. Running the full evaluation suite can make hundreds of calls; use a small chatbot smoke test when checking the setup (the optional single-question evaluation CLI is retained with the limitation noted above).

## Cloud deployment

The hosted version runs both Gradio interfaces inside a single FastAPI application served by Uvicorn on Hugging Face Spaces.

```mermaid
flowchart TD
    A[Hugging Face Space] --> B[FastAPI and Uvicorn]
    B --> C[Chatbot /chat/]
    B --> D[Evaluation dashboard /evaluation/]
    C --> E[Shared RAG pipeline]
    D --> E
    E --> F[(ChromaDB)]
    E --> G[OpenAI API]
```

The V2 deployment initializes a shared vector store on startup. The two interfaces use separately configured authentication credentials, and sensitive values are supplied through Hugging Face Space secrets rather than hard-coded in the application. The Space is public, but both live interfaces require login. The V2 chatbot was smoke-tested in the hosted environment and the evaluation interface was verified to load; the full hosted evaluations have not been rerun. The V2 benchmarks above are from local runs. The clean V2 snapshot excludes the original V1 Git history. Live chat and evaluation requests incur API costs; access credentials are shared privately on request, and application-level usage caps are not currently implemented.

## Limitations and Future Directions

While CySecurityAssist demonstrates promising results across multiple RAG configurations, several opportunities remain for further optimization and evaluation:

- **Knowledge Base Expansion:** Extend domain coverage using independently authored or appropriately licensed resources and evaluate generalization using additional unseen questions.
- **Evaluation Reliability:** Incorporate human-annotated relevance judgments and human assessment of generated answers alongside existing automated evaluation methods.
- **Controlled Experimentation:** Extend the V2 baseline-versus-reranking comparison with repeated runs, fixed candidate sets, independently annotated relevance, and additional retrieval depths and chunk configurations.
- **Performance and Cost Optimization:** Benchmark end-to-end latency, token consumption and inference costs across different configurations.
- **Grounding and Robustness:** Introduce dedicated abstention metrics and adversarial testing; validate unique and complete reranking IDs and measure resistance to unsupported generation and prompt injection.
- **Advanced Retrieval:** Explore hybrid retrieval, source attribution and computationally efficient reranking techniques.

CySecurityAssist is designed for educational and research purposes and is not intended to replace professional cybersecurity advice or production security assessment tools.

## Data Provenance and Usage

**V2 (current local corpus):** 10 curated Markdown documents: five independently prepared educational references covering cryptography, software/web security and secure communication, and five documents based on the author's personal laboratory notes and practical observations. The replacement references use newly written explanations and examples, with technical references listed in the documents (including NIST, OWASP and RFC specifications). The retained laboratory documents identify their provenance as `personal_lab_notes`. The evaluation dataset was revised to align with V2.

**V1 (historical corpus):** The earlier experimental knowledge base included five documents adapted from university lecture slides and five personal laboratory documents. V1 results are retained as historical aggregate benchmarks. Original lecture-derived documents, the original evaluation dataset and earlier vector-store artifacts are not intended for public distribution.

The project focuses on the design, implementation and evaluation of the RAG system. Third-party materials remain subject to their respective ownership and usage rights. The replacement corpus and provenance metadata reduce reliance on university lecture content but do not establish formal legal clearance or a blanket license for third-party sources. Public release requires reviewing applicable rights and licenses, the retained notes and evaluation data, and preparing a clean repository without the restricted V1 content or sensitive information in its history.

## Licensing and reuse

No general open-source or content redistribution license is granted for this repository at this time. Original software and original educational content remain subject to their applicable copyright; referenced third-party materials remain subject to their respective rights and license terms. Public visibility, if enabled, does not constitute permission to redistribute or relicense the corpus or dataset beyond applicable law and platform terms.

## Author

**Ranuga Anthony** — AI & Software Engineer with a focus on LLM-powered applications, Agentic AI, and intelligent software systems.

[GitHub](https://github.com/ranuga-anthony) · [Hugging Face](https://huggingface.co/ranuga-anthony)
