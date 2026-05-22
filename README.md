# Forward deployed Engineer Sheet (180 Q)

A curated, end-to-end coding curriculum designed to take engineers from basic local file manipulation to building decentralized, enterprise-grade multi-agent organizations. 

This repository tracks progress across **6 progressive tiers (30 questions per tier)**, focusing entirely on **local execution** (using frameworks like Ollama, LM Studio, or vLLM paired with open-source models like Llama 3 and Mistral) to master context window constraints, strict data schemas, and resilient agentic loops.

---

## 🗺️ Curriculum Blueprint

| Tier | Architectural Core Focus | Competency Bounds |
| :--- | :--- | :--- |
| **Tier 1** | Foundations & Local Data Operations | CSV/JSON processing, prompt engineering, structured JSON parsers. |
| **Tier 2** | Advanced Data Engineering & Local RAG | Semantic text chunking, local vector DBs (Chroma/Milvus), hybrid retrieval. |
| **Tier 3** | Tool Binding & Function Calling Execution | Native function schemas, sandboxed SQL execution, local web scraping. |
| **Tier 4** | Single-Agent Advanced Design Patterns | ReAct execution loops, self-reflection/correction layers, state persistence. |
| **Tier 5** | Distributed Multi-Agent Collaboration | Hierarchical worker networks, sequential pipelines, consensus voting. |
| **Tier 6** | Enterprise-Grade Corporate Org Simulation | Autonomous C-Suite routing, automated Procurement, compliance networks. |

---

## 📑 The 180-Question Sheet

### Tier 1: Foundations & Local Data Operations (Q001 - Q030)
*Focuses on reading local datasets, parsing raw unstructured text streams, tracking prompt token usages, and enforcing deterministic JSON schemas out of standard model output text.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-001** | Local CSV Metadata Extractor | Parse a local business CSV to extract column names, row counts, and data-types using zero-shot classification prompts. Implement error catching layers to guarantee data fidelity. | Raw CSV filepath | JSON mapping of schemas |
| **LLM-SDE-002** | JSON Constraint Enforcer | Extract entities from a raw unstructured sales email string and map them strictly into a predefined JSON schema without conversational preamble. | Unstructured customer email | Validated strict JSON object |
| **LLM-SDE-003** | Markdown Matrix Converter | Ingest a raw text inventory manifest and structure it dynamically into an aligned markdown table string using local model reasoning. | Text product manifest | Formatted Markdown table string |
| **LLM-SDE-004** | Dynamic File Token Optimizer | Read a local log text file and calculate running token windows to truncate inputs dynamically before hitting context limitations. | Large log file text | Array of sliding-window tokens |
| **LLM-SDE-005** | Structured Regex Post-Processor | Implement an LLM parser wrapper that captures output strings, applies strict regex validations, and falls back to self-correction if invalid. | Raw model completion text | Cleaned, verified production string |
| *...* | *Exercises 006 to 030* | *Progressive scaling of local schema enforcement, raw data mapping, and token constraint validations.* | *Varies* | *Varies* |

---

### Tier 2: Advanced Data Engineering & Local RAG (Q031 - Q060)
*Focuses on slicing enterprise data assets along logical semantic boundaries, building low-latency vector index pipelines locally, and assembling multi-strategy document retrievers.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-031** | Naïve Fixed-Size Text Chunker | Slice a multi-page regulatory PDF text stream into static 500-character segments with a 50-token sequential overlap factor. | Raw unstructured text string | List of string text chunks |
| **LLM-SDE-032** | Semantic Sentential Splitting Engine | Build a dynamic chunker that splits corporate documents along true semantic sentence boundaries instead of basic character ceilings. | Corporate text asset | Array of semantically complete chunks |
| **LLM-SDE-033** | Local Vector DB Indexer Pipeline | Initialize a local ChromaDB collection and vectorize structured enterprise data blocks using localized SentenceTransformers. | Text data chunks | ChromaDB vector embedding records |
| **LLM-SDE-034** | Parent-Child Database Syncer | Create a hierarchical RAG infrastructure where small child chunk vectors point back to large high-context parent rows to optimize search context. | Complex manuals/books | Optimized target high-context rows |
| **LLM-SDE-035** | Hybrid Dense-Sparse Retrieval Merger | Combine semantic vector lookup scores with traditional BM25 keyword matching weights to build an enterprise search reranker. | User search phrase query | Ranked list of context documents |
| *...* | *Exercises 036 to 060* | *Advanced optimization of contextual recall accuracy, data cleaning for vector spaces, and chunk reranking architectures.* | *Varies* | *Varies* |

---

### Tier 3: Tool Binding & Function Calling Execution (Q061 - Q090)
*Teaches local LLMs to interact safely with external files, application gateways, local execution sandboxes, and structural operating system terminal commands.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-061** | Mathematical Native Tool Binder | Provide a local LLM with tool schemas for calculator operations and force it to yield structured arguments instead of hallucinating values. | Word arithmetic problem | JSON payload executing a local tool |
| **LLM-SDE-062** | SQL Query Generator & Sandbox Runner | Take natural language schema questions, generate raw SQLite queries, run them safely in an isolated sandbox, and format results into data matrices. | User reporting question | Structured database query output table |
| **LLM-SDE-063** | Automated Live Web Scraper Tool | Allow a model to call a localized scraping utility to extract competing product prices from target e-commerce HTML strings dynamically. | Target website URL | Cleaned JSON pricing data matrix |
| **LLM-SDE-064** | Local Directory System Operator | Configure an executive agent with safe tools to list files, read directories, and move processed logs based on filename structures automatically. | Directory maintenance target | Operation success file report log |
| **LLM-SDE-065** | Subprocess Command Security Shield | Build a tool that maps structural instructions into secure terminal commands, parsing flags cleanly to prevent prompt injection vectors inside system terminals. | User storage cleanup request | Secure executable shell command execution |
| *...* | *Exercises 066 to 090* | *Binding complex multiple tool matrices, API payload compilation, and secure sandboxed runtime verification hooks.* | *Varies* | *Varies* |

---

### Tier 4: Single-Agent Advanced Design Patterns (Q091 - Q120)
*Implements closed-loop reasoning structures where single agents can dynamically adjust execution paths, analyze runtime error traces, and maintain state over persistent disks.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-091** | Pure ReAct Orchestration Loop | Build an agentic execution loop tracking 'Thought:', 'Action:', 'Observation:' cycles explicitly until target logical parameters resolve. | Multi-step analytical challenge | Full operational trace execution log |
| **LLM-SDE-092** | Self-Correction Reflection Layer | Create a code-generation agent that takes its own runtime compiler failure trace logs and refactors its script output continuously until a zero-error build is hit. | Broken sample python file | Working, auto-corrected script execution |
| **LLM-SDE-093** | Persistent SQLite Memory Store Ledger | Design a conversation agent that records conversation summaries and contextual variables into an external disk database to preserve long-term states across loops. | Iterative multi-turn dialog flow | Updated historical disk state keys |
| **LLM-SDE-094** | Plan-and-Execute Task Decomposition Engine | Build an agent that receives large directives, maps out a dependency graph of sub-tasks, and runs through them sequentially. | Complex composite operational target | Sequential pipeline execution summaries |
| **LLM-SDE-095** | Dynamic Guardrail Output Validator | Intercept final agent completions, run them through an validation check, and force an execution loop fallback if systemic or stylistic violations occur. | Generated market analysis script | Sanitized risk-free execution report |
| *...* | *Exercises 096 to 120* | *Complex logical planning simulations, context window pruning, and state-machine fallback configurations.* | *Varies* | *Varies* |

---

### Tier 5: Distributed Multi-Agent Collaboration Networks (Q121 - Q150)
*Focuses on engineering decentralized communication protocols between multiple specialized models acting as an aligned collaborative pipeline.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-121** | Sequential Two-Agent Assembly Line | Configure a professional Content Writer Agent that passes completed drafts directly to an Editor Agent for validation checks. | Core writing brief directive | Refined, copyedited public-ready output |
| **LLM-SDE-122** | Hierarchical Orchestrator-Worker Router | Deploy an executive director agent that analyzes composite project specifications and splits sub-components among specialized worker nodes. | Large technical document request | Assembled compiled worker output |
| **LLM-SDE-123** | Consensus Voting Triad Network | Deploy three distinct debugging agents with unique prompts to inspect code and run a majority-rules election cycle to approve production deployment. | Source script patch code | Consensus pass/fail audit report log |
| **LLM-SDE-124** | Debate-Driven Fact Checking Duo | Build an adversarial pairing consisting of a Proponent Agent and an Opponent Agent to refine marketing copy propositions through structured debate logs. | Raw marketing strategy brief | Polished, balanced strategy statement |
| **LLM-SDE-125** | Asynchronous Local Message Queue Broker | Connect multiple specialized worker nodes across an architectural framework using an asynchronous event pipeline loop like a local message queue. | High-volume stream of tasks | Processed and closed operation logs |
| *...* | *Exercises 126 to 150* | *Complex communication models, dead-lock prevention inside agent chains, and cross-agent validation layers.* | *Varies* | *Varies* |

---

### Tier 6: Enterprise-Grade Corporate Org Simulation (Q151 - Q180)
*The macro capstone tier. Implements a multi-department organization architecture running complex, automated business processes (like automated Procure-to-Pay and sourcing splits) without human eyes.*

| ID | Coding Exercise Title | Detailed Problem Statement & Constraints | Expected Input Parameter | Expected Output Specification |
| :--- | :--- | :--- | :--- | :--- |
| **LLM-SDE-151** | Autonomous C-Suite Routing Director | Build a core Enterprise Gatekeeper Agent acting as a CEO that triages incoming client deliverables and maps execution pathways across departments. | General corporate strategy directive | Routed operational processing assignments |
| **LLM-SDE-152** | Procurement KYC Validation Officer | Deploy an automated compliance agent that extracts data fields from vendor PDFs and cross-references them against database sheets to track risk factors. | Supplier compliance PDF packet | Approved/Flagged vendor onboarding status |
| **LLM-SDE-153** | Supply Chain Material Demand Forecaster | Design an asset planner agent that evaluates inventory counts against active burn rates to build an explicit Purchase Order document automatically. | Live storage inventory log streams | Validated multi-line production PO data |
| **LLM-SDE-154** | Automated Financial Auditor Ledger Agent | Create a CFO financial clearance agent that verifies raw invoice rows against corresponding Purchase Order records to catch mismatches. | Supplier invoice data payload | Settled payment trigger or anomaly alert |
| **LLM-SDE-155** | Cross-Department Strategic Engine Enterprise | Assemble a full organizational layer where PLM, Procurement, Supply Chain, and Legal agents work in a closed loop to run a multi-step project from scratch. | Macro strategic enterprise directive | Unified execution database settlement logs |
| *...* | *Exercises 156 to 180* | *Scale-testing large corporate agent topologies, multi-layer error fallbacks, and autonomous straight-through processing ledger settlements.* | *Varies* | *Varies* |

---

## 🛠️ Recommended Local Implementation Stack

To get the most out of this sheet, it is highly recommended to run all solutions **locally on your machine** to learn how to deal with real-world compute and layout bottlenecks:

* **Inference Engine:** [Ollama](https://ollama.com/), LM Studio, or vLLM.
* **Open-Source Local Models:** `llama3:8b`, `mistral:7b`, or `phi3:medium`.
* **Agent Frameworks:** LangGraph, CrewAI, or vanilla Python asyncio event loops.
* **Vector Vector Database:** Local ChromaDB instance or Milvus Lite.

## 📈 Tracking Progress

Clone this repository, initialize your workspace, and change the tracking logs in your clone's documentation from `Not Started` to `In Progress` ➔ `Completed` as you compile your Python scripts!

