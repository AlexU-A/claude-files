# Technical Learning Questions

*Consolidated: 2026-01-19*

---

## MCP Architecture

- [x] Can Claude Desktop access local MCP servers? **Yes—via config file, runs locally over stdio or HTTP**
- [ ] How to connect clients' sensitive data (email, systems) to Claude instances you manage without direct access to their credentials
- [ ] Can you host MCP servers centrally that clients connect to (managed MCP model)?
- [ ] Can a single MCP server act as a gateway/proxy to multiple backend MCP services?
- [ ] MCP Desktop configuration setup details

---

## Agents

- [ ] How do agents work in claude.ai vs Claude Code, and what visibility/control do you have?
- [ ] Is Claude's chat interface improving, or should a separate chat agent sit in front of it? **FLAG: Track this area**
- [ ] When and how to use voice agents with clients (e.g., automated interviews)?
- [ ] Agent hosting model: Build/host your own vs. use cloud providers (Google, etc.)

---

## Context Window & Instructions

- [ ] How much instruction can you front-load before it meaningfully impacts available context window?
- [ ] When to work outside Claude (e.g., batch notes locally) vs. inside Claude—avoid waiting on slow feedback loops for fast tasks
- [ ] **Deliverable needed:** Workflow diagrams for suggested processes + notes on software to consider beyond Claude
- [ ] Should a smaller/faster LLM sit in front of Claude to handle routing, triage, or simple tasks?
- [ ] **Research needed:** How does Claude Desktop handle context compaction? Any visibility or controls?
- [ ] **Research needed:** Is there a way to get token counts or context size warnings in claude.ai or Desktop?
- [ ] **Context export/import best practices**

---

## Memory System

- [ ] If working on something stored in memory in one chat, can Claude overwrite that memory from another chat?
- [ ] How to ensure Claude remembers the right thing across conversations?
- [ ] User-controlled memory edits vs auto-derived memories — which is more reliable?

---

## Platform Limits & Behavior

- [ ] **Concurrency limits**: Are there documented limits on how many extended research tasks (or other background operations) can run simultaneously in Claude desktop/web/mobile/Code?
- [ ] **API rate limit responses**: When the API is rate-limited or can't handle more requests, does it return any response (error code, retry-after header, queue position) or just timeout silently?
- [ ] **Plan-specific limits**: What are the current message/usage caps per plan (Free, Pro, Team, Enterprise) by model?

---

## Boundaries & Restrictions

- [ ] Can you monitor when users hit restrictions—to know if you've been too tight?
- [ ] How to detect unanticipated side effects from restrictions?

---

## Enterprise Deployment & Adoption

- [ ] How to deploy Claude across an enterprise—what does that actually look like?
- [ ] Onboarding and ongoing user support ("babysitting")—likely the core service work
- [ ] This is expensive and all-encompassing compared to previous tech shifts
- [ ] **Observation:** Unlike the internet (infrastructural, fragmented), AI feels like "one thing" to users—changes the psychology of adoption

---

## Tools & Recording

- [ ] Best tools for recording/transcribing in-person meetings (no Skype/digital capture)
- [ ] For any tool/capability discovered: are there open source options, and how mature are they?

---

## Resolved Questions

*(Move items here once answered, with resolution and date)*

---

## Current Task Status

### Saunders/Wu Authorship Analysis
- [x] Initial research launched (co-authored NCLC documents)
- [ ] Refine search: Get documents by each author *separately* (with other co-authors, not each other)
- [ ] Fetch and extract text (Claude Code)
- [ ] Run stylometric analysis
- [ ] Compare patterns / attribute sections

---

*To persist: Download this file or save to Google Drive*
