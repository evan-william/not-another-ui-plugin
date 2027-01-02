---
name: ai-llm-features
description: "Design and test generated suggestions, streaming and tool actions when a product relies on model output or human approval."
---

# Ai Llm Features

For NPC perception, goals, and tactical decisions in games, start with [game-ai-and-perception](../game-ai-and-perception/SKILL.md).

1. Identify the user decision supported by the feature. Define usable output, latency and cost limits, and where source material originates.
2. Treat retrieved text and model output as untrusted. Validate structured outputs, keep sensitive input scoped, and gate irreversible actions through existing permissions. Make partial results and retry behavior visible.
3. Evaluate ordinary, ambiguous, empty, malformed, and irrelevant inputs. Inspect rejected outputs and fallback behavior separately from aggregate scores.

## Design for correction

Place the suggestion where the user can judge it. For rewriting, offer a diff next to the original selection. For extraction, pair each proposed field with its source. For a long-running operation, keep a compact task status that can be revisited. A chat panel is useful when follow-up conversation is the task.

Keep generated text, verified facts and committed changes visually distinct. Mark partial output while streaming. Let users stop without losing their input. Recheck the target revision before applying a delayed suggestion. On conflict, show the newer content and offer review.

Exercise cancellation after partial output, an unavailable source, unsupported claims, stale permissions and a tool that succeeds after the client times out. Do not retry a consequential action until its status is known. A generated confirmation is never proof of a write. Verify the destination and show the actual outcome.
