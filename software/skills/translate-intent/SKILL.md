---
name: translate-intent
description: Restate a person's request in the precise terms a senior engineer or designer would use, explaining each term in one line, so they can confirm it before anything is built. Use at triage, and when a plan or pull request describes what was asked.
---
# Translate intent

People describe what they want in their own words: "the button feels slow",
"make the map nicer", "it should not break when the wifi drops". A senior
engineer or designer hears the same request in precise terms: optimistic UI,
perceived latency, graceful degradation. Precise terms lead to precise work.
Translate the request into those terms, explain each one so the person learns
it, and let them confirm the translation before it is built.

## How to translate

1. **Find the core loop.** Name the one job the request is about, the thing
   that must work before anything else matters (the gameplay before the
   graphics, the save before the animation). Put it first.
2. **Keep their boundaries.** A change of mind ("forget the blueprints", "not
   marble, quartz") says what they do not want. Keep it as an explicit
   exclusion, not a lost detail. Keep their own examples and references too
   ("like Tarkov", "like the settings page").
3. **Name the precise term.** For each vague phrase, pick the term of art that
   says what they mean, in the field the request belongs to. Use the term only
   when it fits; do not decorate a clear request.
4. **Explain each term in one line**, in plain words, tied to their request:
   "Optimistic UI: the button shows the change at once and undoes it only if
   saving fails."
5. **Mark what you added.** Anything the person did not say (a number, a
   behaviour on failure, a scope limit) is an assumption. List it separately
   so they can correct it. Never widen the scope beyond what they asked.

## Output

```markdown
### The request, translated
<one paragraph in precise terms, core loop first>

**Not in scope:** <exclusions the person stated or implied>

**Terms**
- <Term>: <one plain line, tied to this request>

**Assumptions to confirm**
- <each thing you added that they did not say>
```

Leave out the terms list when the request is already precise, and the
assumptions list when there are none. Do not change a request that is already
clear just to use vocabulary.

## Starter vocabulary

Not a complete list; use the right term for the field, whatever it is.

- **Feel and speed:** perceived latency, optimistic UI, skeleton screen,
  debounce, prefetching, lazy loading, frame budget, jank.
- **Failure:** graceful degradation, retry with backoff, idempotency, offline
  first, empty state, error boundary, rollback.
- **Layout and flow:** progressive disclosure, visual hierarchy, affordance,
  responsive breakpoints, information density, onboarding, happy path.
- **Data:** source of truth, cache invalidation, pagination, eventual
  consistency, schema migration, validation at the boundary.
- **Games:** core loop, game feel, coyote time, input buffering, hitstop,
  screen shake, easing, global illumination, level of detail.
- **Audio and media:** latency, attack and release, crossfade, normalisation,
  sample rate.
