Merge the pull request that was reviewed, and make sure the default branch still
works.

When a person has already merged it, skip steps 1 to 3 and start at step 4. If
they merged a different commit than the one the verdict covers, list what the
extra commits changed under **Not checked**.

1. **Check the commit.** Compare the pull request's head commit with the one the
   verdict covers. If they differ, merge nothing and say that a newer commit
   needs review. Then run the `check-the-change` script on it, except for an improvement
   round. If it says `owner must look` and the owner has not approved this commit at the
   `approval` gate, merge nothing and say that it needs a new review.
2. **Wait for the checks.** `gh pr checks <url> --watch` follows them. A project
   without checks has only the ones review ran, so say that. If a check fails or
   the branch conflicts, merge nothing and say what failed.
   Then **try it together with the newest default branch**, because two changes that each
   pass can break each other. Fetch, and when the default branch has commits that the pull
   request does not (`git merge-base --is-ancestor origin/<default branch> <sha>` fails),
   merge the two in your checkout only, and run the project's checks on the result:

   ```sh
   git checkout --detach origin/<default branch>
   git merge --no-commit --no-ff <sha>
   ```

   Never push it: the commit to merge stays the reviewed one. Undo it with
   `git merge --abort`. If a check fails that passes on the default branch alone, merge
   nothing and say what failed. Fetch once more before step 3, and
   repeat this when the default branch moved.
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
   When a person made the merge, do not revert it: say what broke, so that
   `implement` fixes it.
6. **Update the criteria list**, starting from the one in the last merge result
   when there is one:
   - **Done**: review confirmed it and it is merged. Name its pull request.
   - **Not checked**: merged, but nobody could check it. Say why.
   - **Remaining**: not built yet, in the order it will be built.

End with one line that says how it went: `merged, nothing remains`,
`merged, a slice remains`, `merged, needs a fix`, `reverted`, `not merged: needs a new review`,
`not merged: needs a fix` or `not merged: waits for a person`.
