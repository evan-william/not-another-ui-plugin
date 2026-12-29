---
name: ux-writing-and-i18n
description: "Write interface labels, instructions, error recovery, and localized strings."
---

# Ux Writing And I18n

1. Read the surrounding screen aloud. Identify the user's next action and the information they already have.
2. Label buttons with a concrete action. Put error messages beside the problem and say how to recover. Keep user-visible strings in existing translation resources. Format dates, numbers, and plurals with locale APIs.
3. Read empty, busy, success, and failure states as one sequence. Try expanded strings, a right-to-left locale where supported, and a screen-reader label.
