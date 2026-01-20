# RAG & Context Management Reference

*Last updated: January 2025*

## Why Claude Code Handles Large Datasets Better

Claude Code and Claude Desktop/Web share the same 200K token context window. The difference is how Claude Code manages it:

1. **Smart file loading** — Only reads files relevant to current task, not everything
2. **Subagents** — Spawns specialized search agents that get their own context windows
3. **Context compaction** — Automatically compresses old content when approaching limits
4. **CLAUDE.md** — Stable project info lives in a file that's always loaded, not in conversation history
5. **Visibility** — Run `/context` to see exactly where tokens are going

## What's Already Available in claude.ai

**Projects with RAG:** When you upload documents to a Project, Claude automatically uses RAG once you exceed context limits. Instead of loading everything, it searches and retrieves only relevant chunks.

Benefits:
- Store up to 10x more content
- Automatic activation when needed
- No setup required

**How to use it:** Create a Project, upload your documents, and start chatting. You'll see Claude using a "project knowledge search tool" when it retrieves from your docs.

## Open Source RAG Options

### For Claude Desktop (via MCP)

| Tool | Description | Complexity |
|------|-------------|------------|
| **ragmcp** | Simple MCP server for RAG with Claude Desktop. Searches text files, returns relevant content. | Low |
| **rag-cli** | ChromaDB + multi-agent framework for Claude Code. No token use for retrieval. | Medium |
| **claude-context + Milvus** | MCP bridge to Milvus vector DB + Ollama for local embeddings. Full local stack. | Higher |

### Standalone RAG Systems (Connect via API)

| Tool | Notes |
|------|-------|
| **Verba** (Weaviate) | Full UI, multiple chunking strategies, supports Claude + other LLMs. Good for non-technical users. |
| **LangChain + ChromaDB** | Most flexible. Build custom pipelines. Lots of documentation. |
| **pgvector + pgai** | PostgreSQL extensions. Good if you're already using Postgres. |
| **LlamaIndex** | Alternative to LangChain, more focused on RAG specifically. |

### Local Embedding Models (No API Costs)

- **Ollama** — Run embedding models locally (e.g., nomic-embed-text)
- **Sentence Transformers** — all-MiniLM-L6-v2 is fast and good enough for most use cases
- **HuggingFace** — Various models available

## Architecture Patterns

### Pattern 1: Claude Desktop + Local RAG (Recommended Start)

```
Your Documents → ChromaDB (local) → MCP Server → Claude Desktop
```

- Documents chunked and embedded locally
- MCP server exposes search tool to Claude
- Claude queries when it needs context
- No cloud dependencies for retrieval

### Pattern 2: Full Local Stack

```
Documents → Ollama (embeddings) → Milvus/Chroma → MCP → Claude Desktop
                                                    ↓
                                            Local LLM (fallback)
```

- Everything runs on your machine
- Can use local LLM for simple queries, Claude for complex ones
- Maximum privacy, no data leaves your system

### Pattern 3: API-Based RAG Pipeline

```
Documents → Embedding API → Vector DB (cloud or local) → Your App → Claude API
```

- More control over the pipeline
- Can add custom logic (reranking, filtering, etc.)
- Good for building products/services

## Best Practices

### Chunking Strategy

- **Semantic chunking** — Split on meaning boundaries, not fixed sizes
- **Overlap** — Include some overlap between chunks to preserve context
- **Metadata** — Store file names, sections, dates with each chunk

### Retrieval

- **Hybrid search** — Combine semantic (vector) + keyword search
- **Reranking** — Use a cross-encoder to rerank initial results
- **Top-k tuning** — Start with 3-5 chunks, adjust based on results

### Session Management

- End each session with a summary note
- Store summaries in a searchable format
- Use hierarchical memory: summaries → full sessions → raw docs

## Quick Start Recommendations

| Use Case | Recommendation |
|----------|----------------|
| Just want it to work | Use Projects in claude.ai |
| Need local/private | ragmcp + Claude Desktop |
| Building a product | LangChain + ChromaDB + Claude API |
| Already use Postgres | pgvector + pgai |
| Want a UI | Verba |

## Resources

- [ragmcp](https://github.com/mr-dojo/ragmcp) — Simple MCP RAG server
- [rag-cli](https://github.com/ItMeDiaTech/rag-cli) — Claude Code RAG plugin
- [Verba](https://github.com/weaviate/Verba) — Full RAG UI
- [LangChain RAG docs](https://python.langchain.com/docs/tutorials/rag/)
- [ChromaDB](https://www.trychroma.com/) — Simple vector database
- [Anthropic RAG tutorial](https://anthropic.skilljar.com/claude-with-the-anthropic-api/287767)
