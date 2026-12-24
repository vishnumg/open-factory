Make the coloring book that was asked for.

If this came back from review or from the requester, change the book as they say, on the
same branch and pull request. If that pull request is already merged, start a new branch
from the default branch and open a new one. Otherwise:

1. List everything the request asks for: theme, pages, paper, color, who it is for, and
   anything else. Your instructions fill in only what it leaves open.
2. Choose a different scene or composition for each page, and settle the level of detail.
3. On a new branch, draw each page as `<theme>/page-1.svg`, `page-2.svg` and so
   on, where `<theme>` is a short folder name such as `sea-animals`. If that
   folder or branch exists already, add a number.
4. Build `<theme>/book.pdf` and look at every page of it, as your instructions
   say. Redraw what does not look right.
5. Go through your list and check each point against the pages.
6. Commit the folder, push the branch and open a pull request. Do not merge it.

End with the pull request's URL, the path of the PDF, your list with how each point was
met, and one line on each page.
