Review the pull request, from the implement stage or from an improvement round,
and give one verdict.

1. State what the change must do, from the request, the plan and the pull
   request.
2. Run the project's checks, and try the change the way a user would.
3. Try to break the change, and prove each problem with a command.
4. Name the one fact the change is safe because of, and prove it.
5. Say for each acceptance criterion the change covers whether it is met, not
   met, or could not be checked and why.
6. Check the feature specs and decision records against the code.
7. For a pull request from an improvement round, apply the rule for a better
   factory instead of steps 2 to 6.
8. Decide whether the owner must see it, for one of the reasons in your
   instructions and no other.
9. Answer with one verdict and the full commit SHA it covers: PASS, PASS+NOTES,
   FAIL, FAIL+NOTES or HUMAN, with each finding's command and output, any
   notes, or the reason and one question for the owner. Post the same verdict
   as a comment on the pull request.
