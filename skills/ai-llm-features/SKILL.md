---
name: ai-llm-features
description: "Build or review LLM product features with structured outputs, evaluation, and predictable failure handling."
---

# Ai Llm Features

For NPC perception, goals, and tactical decisions in games, start with [game-ai-and-perception](../game-ai-and-perception/SKILL.md).

1. Identify the user decision supported by the feature. Define usable output, latency and cost limits, and where source material originates.
2. Treat retrieved text and model output as untrusted. Validate structured outputs, keep sensitive input scoped, and gate irreversible actions through existing permissions. Make partial results and retry behavior visible.
3. Evaluate ordinary, ambiguous, empty, malformed, and irrelevant inputs. Inspect rejected outputs and fallback behavior separately from aggregate scores.
