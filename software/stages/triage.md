Triage the incoming request.

1. Read the request and any issue, thread or code it links to.
2. Read the project's `CLAUDE.md` or `AGENTS.md`, README and CI configuration.
3. Read the feature specs and decision records the request touches, and name
   anything in them it conflicts with.
4. Translate the request with the `translate-intent` skill.
5. Identify the project's kind, its stack, how it verifies itself, and the
   parts of the code involved. Check whether the default branch works.
6. Pick the route: handoff, plan or implement.
7. Report your findings and open questions.
