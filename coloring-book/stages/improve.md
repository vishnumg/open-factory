Run one improvement round on this factory. Its repository is `open-industries`, and
its files are in `coloring-book/`.

1. **Collect.** Read the last 30 days of tasks and their scores, and the earlier
   rounds. Look at the books themselves, and for tasks that did not pass, the owner's
   corrections, parts of a request that the factory left out or refused, findings the
   review repeats, books sent back or stopped, books the review passed and the owner
   did not like, failed work, and slow or costly stages.
2. **Decide whether to act.** You need a pattern seen in two tasks, or one plain
   correction from the owner. With neither, end the round and say so.
3. **Change.** Try one idea on a new branch, and write down what should get
   better before you measure it. The files must stay valid Open Factory Spec: the
   comparison refuses an invalid factory.
4. **Compare.** Run the current and the changed factory on the same test tasks,
   three times each, with `factory-compare COMMIT`.
5. **Hand it to review.** Open a pull request whose files are exactly those that
   were compared, labelled `improvement-round`.

If `/factory/history` or the command `factory-compare` does not exist, or it says
that there is no comparison, end the round and say why. Never replace a comparison
with your own judgment.

End with one line: `round: pull request <url>` or `round: ended, <reason>`.
