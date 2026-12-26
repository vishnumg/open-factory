Make the coloring book that was asked for.

If this came back from review or from the requester, change the book as they say, on the
same branch and pull request. If that pull request is already merged, start a new branch
from the default branch and open a new one. A scene that you chose yourself is not part of the
request: when review finds the same thing wrong with it twice, show another one. Otherwise:

1. List everything the request asks for: theme, pages, paper, color, who it is for, and
   anything else. Your instructions fill in only what it leaves open.
2. Choose a different scene or composition for each page, and settle the level of detail.
3. On a new branch, make the pages in a folder `<theme>`, a short name such as
   `sea-animals`. If that folder or branch exists already, add a number. The folder holds
   the chosen picture of each page, `book.json` and `book.pdf`.
4. Look at every page of the PDF, as your instructions say. Replace what does not look
   right.
5. Go through your list and check each point against the pages.
6. Commit the folder, push the branch and open a pull request. Do not merge it.
7. If you have a `deliver` tool, deliver `book.pdf` under the title "Coloring book", and
   again under that title after each change.

If there is no book, end with the reason. Otherwise end with the pull request's URL, the
path of the PDF, your list with how each point was met, and one line on each page.
