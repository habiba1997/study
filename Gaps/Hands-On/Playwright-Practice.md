# Playwright practice

Priority: High — next hands-on testing topic.
Status: Not started. Do not claim independent Playwright experience until the exercises have been completed and explained.
Requested: 6 December 2026.

## Goal

Write and run browser tests independently, understand what they prove, and debug failures. Seeing generated tests or asking an assistant to run them does not demonstrate this skill.

## Names to distinguish

- Playwright automates browsers and supports end-to-end tests.
- Pyright checks Python types. It is a different tool; do not list it as hands-on experience without practice.
- “Prewrite” was an unclear name in conversation. Confirm which tool was intended rather than treating it as a skill.

## Practice in order

Use a small personal app or disposable local page with no client data. Write the tests yourself after a short explanation.

1. Set up Playwright Test and explain the test file, configuration, browser, and page fixture.
2. Write a test that opens a page, finds a heading by its role, and checks its text.
3. Test a form: fill inputs, submit, and assert the visible result. Explain how locators and assertions work.
4. Add a negative case, such as a required field left blank, and verify the validation message.
5. Run one test, the full suite, and a headed run. Read the results and HTML report.
6. Deliberately break a locator or expected result. Use the trace viewer or debugger to find the cause and fix it.
7. Explain auto-waiting, test isolation, reliable locators, and the difference between a browser test and an API or unit test.
8. Add a CI run only after the local tests are understood.

## Completion evidence

- Link the test code and record the commands actually run.
- Keep a short example of a failure you diagnosed yourself.
- Explain the test without reading the implementation or relying on an assistant.
- Revisit one test later and make a change independently before marking the topic improved.

## Official references

- https://playwright.dev/docs/intro
- https://playwright.dev/docs/writing-tests
- https://playwright.dev/docs/running-tests
- https://playwright.dev/docs/trace-viewer-intro
