# Illustration Ideas for "The LLM Can't Call a Tool"

## Overview

The article traces a narrative arc: *text generator → connected to the world*. Illustrations should reinforce the cumulative nature of the story — each section adds a layer, and the final picture (MCP) is the sum of all layers.

---

## Intro

**"The LLM Can't Call a Tool" — Opening Visual**

A clean split diagram: on the left, a box labeled **LLM** with a single input (text) and a single output (text). On the right, a rich web of external systems — databases, APIs, search engines, calendars, code interpreters. A dotted line separates the two halves, labeled: *"The LLM cannot cross this line on its own."*

Purpose: anchor the core premise visually before any prose.

---

## Section 1 — What Is an Agent?

**The Perception-Action Loop**

A circular arrow diagram:
```
Perceive → Decide → Act → Observe → (back to Perceive)
```
The center of the circle: **LLM**. Each arrow labeled with the corresponding concept:
- Perceive = context window
- Decide = next-token prediction
- Act = text output
- Observe = injected result

A second, simpler version of the same loop *without* an LLM (a thermostat, a chess engine) to show the concept is general, then the LLM version to show what's new.

---

## Section 2 — What Is an LLM?

**Token-by-Token Generation**

A horizontal sequence showing how a sentence is generated one token at a time:

```
[The] → [capital] → [of] → [France] → [is] → [Paris]
```

Below each token: a small probability distribution bar chart (most mass on the chosen token, some on alternatives). Visual message: *the LLM is a sampling machine, nothing more*.

**Timeline: LLMs reaching the public**

A minimal horizontal timeline with two markers:
- May 2020: GPT-3 (researchers)
- Nov 2022: ChatGPT (everyone)

Keep it sparse — the point is just to orient the reader in time before the RAG/ReAct dates that follow.

---

## Section 3 — RAG

**RAG Architecture Diagram**

Three-stage flow, left to right:

```
Query → [Retriever] → Relevant Documents
                              ↓
                    [LLM Context Assembly]
                              ↓
                         LLM → Answer
```

Highlight the "external store" (vector DB / search index) as a cylinder off to the side, with an arrow from the Retriever to the store and back. This emphasizes that the knowledge lives *outside* the model.

**Conceptual callout box:**
> "The LLM is the reasoning engine. The external system is the memory."

This is the article's first major theme, worth making visually explicit.

---

## Section 4 — ReAct

**The Thought-Action-Observation Loop**

Show the ReAct loop as an unrolled sequence (time flows downward):

```
┌─────────────────────────────────┐
│ Thought: I need the population… │  ← LLM generates
├─────────────────────────────────┤
│ Action: search("France pop…")   │  ← LLM generates
├─────────────────────────────────┤
│   [Application code parses]     │  ← NOT the LLM
│   [Calls search API]            │
├─────────────────────────────────┤
│ Observation: ~68 million        │  ← Injected back
├─────────────────────────────────┤
│ Thought: Now I can answer…      │  ← LLM generates
└─────────────────────────────────┘
```

Use a visual distinction (color or border style) to separate LLM-generated rows from application-code rows. This is the key insight of the section: *the LLM only produces text; something else does the work*.

**The Fragility Problem**

A small "failure case" callout: show the same Action line with a subtle typo (`serach` instead of `search`, or extra whitespace). The parser produces a red error. Visual message: *one character breaks the loop*.

---

## Section 5 — Constrained Generation

**Token Masking Diagram**

At a single decoding step, show the probability distribution over the vocabulary. Some tokens are highlighted in green (valid given the schema), many are crossed out in red (would violate the schema). The sampling only happens over green tokens.

Below: two outputs side by side:
- **Without constraints**: `{"name": "Paris" "population": ...}` — missing comma, parser fails
- **With constraints**: `{"name": "Paris", "population": ...}` — always valid

**Reliability curve (schematic)**

A simple bar chart or arrow graphic:
- Prompt engineering alone: ~80–95% valid JSON
- Constrained generation: ~100% valid JSON

Not a real graph — just a schematic to make the improvement visceral.

---

## Section 6 — Function Calling

**Function Calling as a Standardized ReAct**

Two columns:

| Raw ReAct (Section 4)          | Function Calling (Section 6)       |
|--------------------------------|------------------------------------|
| Tools described in prose       | Tools as JSON schemas              |
| Custom text parser             | Native API parsing                 |
| Fragile format                 | Guaranteed structured output       |
| Ad hoc conversation format     | Standardized `tool_call` messages  |

This is a before/after that shows what changed — not a new concept, but a hardening of the existing one.

**The Function Calling Round-Trip**

A numbered sequence diagram (like an API call flow):

```
1. Developer → API: message + tool schemas
2. API → LLM: (internally)
3. LLM → API: tool_call { name, arguments }
4. API → Developer: tool_call response
5. Developer: executes the actual function
6. Developer → API: tool result message
7. API → LLM: (internally)
8. LLM → API: final answer
9. API → Developer: assistant message
```

Boxes for Developer, API, LLM — arrows numbered 1–9. Emphasize step 5 (developer executes) as the step that never moves inside the model.

---

## Section 7 — MCP

**MCP Architecture Diagram**

This is the article's culminating diagram. Show the full distributed picture:

```
┌──────────────────────────────────────────┐
│           LLM Application                │
│  ┌──────────┐    ┌──────────────────┐    │
│  │   LLM    │◄──►│   MCP Client     │    │
│  └──────────┘    └────────┬─────────┘    │
└───────────────────────────┼──────────────┘
                            │ HTTP / stdio
           ┌────────────────┼────────────────┐
           ▼                ▼                ▼
    ┌─────────────┐  ┌─────────────┐  ┌──────────────┐
    │ MCP Server  │  │ MCP Server  │  │  MCP Server  │
    │ (filesystem)│  │  (GitHub)   │  │  (database)  │
    └─────────────┘  └─────────────┘  └──────────────┘
```

Annotations:
- "Same JSON schema format as function calling" (arrow to tool definitions)
- "Published dynamically at startup" (arrow to tool catalog)
- "Any client ↔ any server" (label on the protocol layer)

**The Lineage Diagram**

A vertical stack showing how each layer builds on the previous:

```
RAG                → External knowledge
  ↓
ReAct              → Decision loop (but fragile)
  ↓
Constrained gen.   → Reliable structured output
  ↓
Function calling   → Standardized tool use
  ↓
MCP                → Distributed, composable, open
```

Each row: name + one-phrase description of what it added. This is the article in five lines — ideal as a closing visual or section header image.

---

## Conclusion

**"The Layer You Just Learned to See"**

Return to the opening split diagram (LLM | world), but now the dotted line is filled in with the full stack:

```
LLM
  │ text output
  ▼
Function Calling layer (constrained generation)
  │ structured tool invocations
  ▼
MCP Client / Application code
  │ HTTP calls
  ▼
MCP Servers / External systems
```

The gap that was empty in the intro is now bridged. Same two halves; now you can see the bridge.

---

## Diagram Format Notes

- **Preferred style**: clean line diagrams, monospace labels, minimal color (one accent color per section to mark what's new)
- **Avoid**: photorealistic renders, excessive gradients, decorative icons that distract from structure
- All diagrams should work in **light mode and dark mode** (use transparent backgrounds)
- Code/text excerpts (like the ReAct loop) can be literal monospace blocks — they don't need to be "designed"
- The **Lineage Diagram** (Section 7) and the **Opening/Closing Split** are the two highest-value illustrations; prioritize these if resources are limited
