# Behavioural: Teamwork

## Q1. Tell me about a time you worked in a team to solve a difficult problem

Use the STAR structure — Situation, Task, Action, Result:

- **Situation:** "In my final-year group project, we were building a booking system and, two weeks before the deadline, our database kept timing out under load."
- **Task:** "I was responsible for the backend, and we needed the demo to handle 50 concurrent users."
- **Action:** "I profiled the queries, found an N+1 query in the booking flow, added an index on the booking date, and moved the report generation to a background job. I explained the change to the team and paired with a teammate to test it."
- **Result:** "The demo handled 100 concurrent users without errors, and we got the top mark in our cohort."

Keep it specific: name the problem, your role, and a measurable outcome.

## Q2. How do you handle working with a teammate whose code style is different from yours?

Don't make it personal — agree on a shared standard. Suggest adopting the team's linter and formatter (for example, Black for Python), so style is enforced automatically instead of argued about in reviews. In code reviews, focus on correctness and readability, and ask questions ("What do you think about naming this `calculate_total`?") rather than giving orders. If a real disagreement remains, bring it to the team and decide together, then follow the decision even if it wasn't your preference.
