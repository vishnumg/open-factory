---
name: check-the-change
description: A script that reads a change and says whether it goes back to the author, needs the owner, or is the reviewer's to decide. Use before opening a pull request, in every review, and before a merge.
---
# Check the change

`check_change.py` is next to this file. Run it in the project's checkout, with the branch the
change will be merged into and the change's commit:

```sh
git fetch origin
python3 check_change.py origin/<default branch> <commit>
```

Call it by its full path. Its last line is the result:

| Result | Exit code | What it means |
| --- | --- | --- |
| `reviewer decides` | 0 | Nothing here needs the owner by itself. The reviewer still looks, and may ask the owner |
| `owner must look` | 3 | It touches the database, sign-in or permissions, billing, secrets, the public API or the automatic checks |
| `back to the author` | 4 | Tests are gone or switched off. When the owner must look too, the line says so |
| `owner must look` | 1 | The script failed. A change it cannot read goes to the owner |

- **`owner must look` is final.** The reviewer cannot overrule it, also when the change is
  harmless. The owner sees which file it was and answers in a moment.
- **`back to the author` has one way out:** the plan names the tests that go away, and why. Quote
  that line. Without a plan, the request itself has to ask for it.
- **`For the reviewer`** lists what to look at: tests that were replaced, new tests that skip
  themselves, and settings that can switch a check off. Say for each what it does.
- It reads names and patterns, not meaning. A sensitive change under an innocent name gets past
  it, so finding nothing is no proof.
- Never change code, names or tests to get another result.
