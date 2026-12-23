Merge the pull request that was reviewed, and make sure the default branch still
works.

1. **Check the commit.** Compare the pull request's head commit with the one the
   verdict covers. If they differ, merge nothing and say that a newer commit
   needs review.
2. **Wait for the checks.** `gh pr checks <url> --watch` follows them. A project
   without checks has only the ones review ran, so say that. If a check fails or
   the branch conflicts, merge nothing and say what failed.
3. **Merge that commit and no other:**
   `gh pr merge <url> --squash --delete-branch --match-head-commit <sha>`, or
   the merge method the project requires. Never pass `--admin`, never change
   branch protection, and never push to the default branch. If GitHub refuses
   the merge, for a review a person must give for example, stop there and say
   what it waits for.
4. **Check the default branch.** Wait for its checks on the merge commit. When it
   has none, run the project's checks on a fresh checkout of it.
5. **Revert what broke.** If the merge broke them, and they passed before it,
   open a pull request that only reverts the merge, wait for its checks, merge
   it, and check the default branch again. Never edit the change to repair it.
6. **Update the criteria list**, starting from the one in the last merge result
   when there is one:
   - **Done**: review confirmed it and it is merged. Name its pull request.
   - **Not checked**: merged, but nobody could check it. Say why.
   - **Remaining**: not built yet, in the order it will be built.

End with one line that says how it went: `merged, nothing remains`,
`merged, a slice remains`, `reverted`, `not merged: needs a new review`,
`not merged: needs a fix` or `not merged: waits for a person`.
