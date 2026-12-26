Implement one slice: the change described by the triage findings and the plan,
limited to the acceptance criteria this slice covers.

1. Find out where the work stands. A pull request that is still open and came
   back from review or merge: stay on its branch. Anything else: fetch the
   default branch and start a new branch from it. After a merge, take the first
   item the merge stage lists as remaining. When triage found the default branch
   broken, its repair comes first, alone.
2. Read the relevant code before editing it.
3. Make the change in small, checked steps, with tests for each acceptance
   criterion or, for a bug, a reproduction that fails before the fix. See every new
   test fail without the change.
4. Update the feature specs and decision records the change touches, in the
   same pull request.
5. Run the project's checks, check the change the way a user would, also at full
   size, and run the `check-the-change` script.
6. Open or update the pull request, and include the verification output. Give
   its URL, its head commit, and which criteria it covers.
7. If you have a `deliver` tool, deliver the pull request's URL, with the pull
   request's title as its title.
