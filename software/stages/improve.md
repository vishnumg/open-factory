Run one improvement round on this factory. Its repository is `open-industries`, and
its files are in `software/`.

1. **Collect.** Read the last 30 days of tasks and scores, what reviewers and authors
   said to each other in each task and on its pull request, and the earlier rounds. Look
   for grades that did not pass, the same kind of review finding or note in several tasks,
   failed work, the owner's corrections, reverted merges, work sent back again and again,
   slow or costly stages, a pass that was later reverted or corrected, a HUMAN the owner
   approved unchanged, and things workers keep working out from scratch.
2. **Find the cause.** For each result that was not acceptable, say why it is not, and why
   the factory made it that way, as your instructions say. Mark each cause as proven or
   likely.
3. **Decide whether to act.** You need one of these: a proven cause, also when it showed in
   only one task; a plain correction from the owner; or a likely cause behind the same
   problem in two tasks. With none, end the round and say so, and list the likely causes
   with what would prove them.
4. **Change.** Take the one cause that costs the most, and make the change that best keeps it
   from happening again, on a new branch. Try it on the case it comes from, and make
   a small reproduction of a proven cause with a made-up input. Write down what should get
   better before you measure it. The files must stay valid Open Factory Spec: the
   comparison refuses an invalid factory.
5. **Compare.** Run the current and the changed factory on the same test tasks,
   three times each, with `factory-compare COMMIT`.
6. **Hand it to review.** Open a pull request whose files are exactly those that
   were compared, labelled `improvement-round`.

If `/factory/history` or the command `factory-compare` does not exist, or it says
that there is no comparison, end the round and say why. Never replace a comparison with your own judgment.

End with one line: `round: pull request <url>` or `round: ended, <reason>`.
