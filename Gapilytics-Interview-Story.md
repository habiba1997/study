# Gapilytics revamp — interview account

Use only contributions you can personally substantiate. This is a concise account of the Learning recommendation work discussed and tested here, not a claim that every revamp component was authored individually or deployed.

**Problem.** Employees need relevant learning links for a skill gap. Providers have different MCP tools and input schemas, and one provider can fail or change independently.

**Flow.** A signed-in web request reaches Learning Service. It checks saved recommendations first. On a miss, LangGraph fans out one worker per enabled provider, with a concurrency limit. Each worker uses the MCP client to discover allowed tools, builds or plans calls, validates arguments against discovered schemas, calls MCP, and grounds extracted links in actual tool results. The graph's `runs` reducer concatenates worker results. A ranking node merges and deduplicates candidates; the model returns ranked indexes, and code maps them back to unchanged URLs. Learning saves a sufficient result set.

**Design choice and trade-off.** The baseline builds known provider calls in code, which is predictable and inexpensive but can omit filters or become stale when schemas change. A local model-planning experiment passes discovered tool definitions and user context to `learning.tool-planner`. Code still enforces the allowlist, schema, call limit, URL grounding and duration rules. This separates creative search planning from safety and business rules.

**Evidence and limitation.** A six-request local comparison across three Java/Spring cases used a separate database and real local Gateway/MCP calls. The baseline returned the requested two links in two cases; model planning did so in one. Returned links met the specified duration bounds. This small run does not establish relative relevance: human review scores were not collected. The experiment is local and uncommitted as of 2026-12-01, with no PR or Jira Story yet.

**Interview-ready phrasing.** “I investigated a Learning recommendation workflow that searched multiple MCP providers concurrently. LangGraph handled fan-out and result collection; provider workers discovered allowed tools, validated each call, and grounded links in real responses. I compared a deterministic request builder with model-generated provider requests using an isolated local benchmark. The first results showed dynamic filters working, but also more insufficient-result cases, so I kept quality claims limited and proposed a larger blind relevance evaluation before changing the default.”

## Learning and certificate recovery practice

[Worked journeys and failure scenarios](Gaps/Domains/Learning-and-Certificate-Recovery.md) · [36 interview questions](Interview-Exams/Tracks/B12.md)
