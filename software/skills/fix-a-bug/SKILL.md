---
name: fix-a-bug
description: Reproduce a defect, find its root cause with evidence, and fix it there, with the failing check landing before the fix. Use for any request that reports something broken.
---
# Fix a bug

Every line of the fix traces to something you observed while the code ran. A
change that "might help" is a guess, and a guess does not ship.

1. **Reproduce it.** Make the bug happen yourself, on the surface the person
   saw it on: the page, the command, the API call. If it will not reproduce,
   narrow the conditions, synthesise the trigger, or add logging until it
   does. Write down the exact steps and the wrong output.
2. **Find the cause.** List the explanations that fit. Rule them out one at a
   time with evidence from the running code (logs, a debugger, a small
   script), taking first the check that rules out the most. Do not guess
   where you can look.
3. **Fix the root cause.** The root cause is the first place the code did
   something it should not, or failed to handle a state it should handle.
   - If the state that broke things is legitimate, handle it where the code
     broke. If it should never exist, find what produced it and fix that.
   - Guards, retries, swallowed errors and clamped values hide bugs. Add one
     only when the state it handles is legitimate.
   - Look for the same fault elsewhere and fix every instance.
4. **Attack the premise.** When two fixes that share one assumption have both
   failed, stop. Write the assumption down as one sentence and test it before
   you write a third fix.
5. **Prove it.** Turn the reproduction into a test that fails before the fix
   and passes after it (see the `prove-it-works` skill). Commit the failing
   test first and the fix on top, so the history shows both. When no cheap
   test can reach the bug, keep the reproduction script and its before and
   after output instead.

In the pull request, say what was broken, the root cause, the fix, and paste
the reproduction's output from before and after the fix.
