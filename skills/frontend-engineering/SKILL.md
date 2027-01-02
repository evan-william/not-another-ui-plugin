---
name: frontend-engineering
description: "Implement frontend behavior when connecting a rendered route to forms, navigation, asynchronous data or shared state."
---

# Frontend Engineering

1. Trace the route, data owner, validation, and existing component primitives. Map state transitions before adding state variables.
2. Keep server state, URL state, and transient interaction state in their established homes. Use stable identifiers through updates. Preserve focus and other caller-visible behavior during mutation and retry.
3. Verify the actual route with production-shaped data on desktop and mobile. Exercise fast input, stale responses, and recovery on a failed request.

## Walk one object through the UI

Choose a stable object ID and follow it from route to query, rendered item, edit request and confirmed result. Reorder the list during editing. A field retaining the previous row's value usually points to identity or state ownership. Reproduce that before adding reset effects.

1. Keep a useful first render. Reserve image dimensions, retain the last trustworthy content during refresh and distinguish initial loading from a background update. Skeletons should match the real text and media geometry.
2. Drive layout from the space a component receives. Try it in a sidebar and a full page, with one long unbroken identifier, a missing image and a translated action. Fix intrinsic sizing and wrap behavior before adding breakpoints.
3. Make submit behavior explicit during uncertainty. Guard duplicate requests at the operation boundary. Only roll back the optimistic change owned by the failed operation. A later successful edit must survive.
4. Verify deep links, back and forward, refresh and reopening after a deploy. Keep shareable filters in the URL when appropriate. Never put private drafts or credentials there.

When using a reference, map its behavior onto the existing primitives. Inspect computed type, hit areas, focus order and loading in the rendered app. Avoid shipping a second button or dialog system to match one screenshot.
