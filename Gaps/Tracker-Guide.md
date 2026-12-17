# Backend learning tracker

Use the [queue](Knowledge-Gaps.md), [progress](Learning-Progress.md) and [attempts](Exam-History.md). The current source is the published branch `review/b01-backend-2026-12-17` of habiba1997/study. It supersedes the fixed December lesson plan. Keep the branch available until the scheduler is explicitly moved.

Both JSON files contain a topics array joined by stable KG identifiers. Dates use YYYY-MM-DD. Null means unavailable or unassessed. Prior observations stay in the dated notes. The Markdown dashboards are generated. Edit the underlying records and regenerate.

- [Gap-Tracker.json](Gap-Tracker.json) includes title, category, subcategory, subtopics, description, sources relative to the repository, question IDs, evidence, history, dates and retest target. Knowledge is a narrow estimated percentage interval or null. Confidence, practical ability and study minutes are separate. Correct and incorrect count documented attempts. A deferred clarification or explicit unknown adds neither. Severity describes need within a priority tier.
- [Learning-Progress.json](Learning-Progress.json) stores confirmed email status, date, message reference, article title and append-only delivery history. Reading confirmation and date, retest and score, mastery, review date and notes are independent. No article has been presumed delivered. Sent means confirmed Gmail sending, not proof of reading or inbox receipt.
- [Exam-History.md](Exam-History.md) holds submissions. Follow [grading instructions](../AGENTS.md) after every exam.

### Selection

P0 Java, P1 Spring and migrations, P2 data, P3 systems, P4 testing and tools, P5 AI with DeepEval last. Only eligible active or improved topics can enter. Exclude mastered, inactive, already emailed unless repeat_requested, frontend, certification and coding exercises. Within a tier take available prerequisites first, then lower estimated midpoint, more wrong answers and stable ID. Unassessed bands follow measured gaps within their tier. A delivered prerequisite only clears scheduling order. It proves no learning.

### Commands from the repository root

- `python3 Gaps/tracker.py build` adds missing progress rows and regenerates both dashboards.
- `python3 Gaps/tracker.py check` checks structure, references, links, ranges, dates and dashboard freshness.
- `python3 Gaps/tracker.py next` reads the queue without modifying files.
- Only after confirming Gmail sending, run `python3 Gaps/tracker.py sent ID YYYY-MM-DD MESSAGE_ID "ARTICLE TITLE"` on fresh state. Recheck and commit the progress data and both generated views. An explicit repeat consumes the repeat flag. Never overwrite concurrent updates or retry an ambiguous send without checking Sent first.

There is no background exam listener. Future grading sessions maintain the data using AGENTS.md. The device scheduler retrieves current GitHub data at execution time.
