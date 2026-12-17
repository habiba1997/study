# Backend exam history

Append dated attempts. Keep the submitted wording, answers and confidence even after a later correction. Track reading and delivery in [learning progress](Learning-Progress.md).

## Earlier assessment records

- [27 October 2026 · questions 15–24](Domains/Interview-Review-2026-10-27.md) includes the corrected assessment of the valid HashSet algorithm.
- [29 October 2026 · questions 25–32](Domains/Interview-Review-2026-10-29.md) separates recall from explanations and uncertain answers.
- [13 November 2026 · Valeo](Domains/Valeo-Exam-Follow-Up-2026-11-13.md) records FizzBuzz and SQL attempts. Unanswered prompts remain unscored.

## 17 December 2026 · B01 Part 1 · adapted exam

9 correct and 6 incorrect in 15 scored responses (60%). Four explicit unknowns and one clarification remain separate. B01-08 and B01-20 selected incorrect options but neither counts as a scored error. Of the three guesses, 11 was correct and 18 and 19 were incorrect. Only 10 was a confident error. No code was submitted. [Original assessment](B01-2026-12-17.md) · [Current gaps](Knowledge-Gaps.md)

|ID|Submitted answer|Confidence|Outcome|Expected|Evidence or retest|
|---|---|---|---|---|---|
|B01-01|A|Sure|Correct|A|Explain payment contract and shared construction separately|
|B01-02|B|Sure|Correct|B. public Integer read()|Recheck visibility and covariant returns|
|B01-03|B|Unsure|Incorrect|C|Reference identity versus content|
|B01-04|x|Sure|Correct|x|Discarded concat result understood|
|B01-05|C|Sure|Correct|C|Review lock scope and compound operations|
|B01-06|True|Sure|Correct|True|Record aliasing recognized|
|B01-07|B|Unsure|Incorrect|A|Equal hashes do not guarantee equal keys|
|B01-08|B|Clarify|Deferred · clarification|C|New capacity rule, clarify before retest|
|B01-09|False|Unsure|Correct|False|Recheck mutable keys without options|
|B01-10|A|Sure|Incorrect|B|Primary versus suppressed exception reversed|
|B01-11|False|Guessing|Correct by guess|False|Visibility understood in part, atomicity unclear|
|B01-12|I do not remember.|DK|Unknown|payload (claims set) · the earliest time the token may be accepted|Forgot JWT timing term|
|B01-13|A|Sure|Correct|A|Local qualifier recognized|
|B01-14|This is the N+1 problem. 31 SELECT statements. One for all 30 orders and another 30 statements for the customers of the individual orders.|Sure|Correct|31 SELECTs|N+1 correctly explained|
|B01-15|I do not know.|DK|Unknown|C|Tenant terminology and index ordering|
|B01-16|I cannot remember.|DK|Unknown|heap dump|Forgot heap diagnostic term|
|B01-17|B|Unsure|Incorrect|A. O(n)|Minimum selection versus sorting|
|B01-18|True|Guessing|Incorrect|False|Signed subtraction overflow|
|B01-19|A|Guessing|Incorrect|B. O(1) extra space|Auxiliary space without a copy|
|B01-20|C|DK|Unknown · selected C is incorrect|B|Unfamiliar with warmer-day state|

<details><summary>Adapted prompts and options used for grading</summary>


### B01-01

```text
CardPayment and CashPayment both need a pay() method.
They have no shared code or fields.

Every Employee has an ID, and the ID should be validated
in a shared constructor.

What would you use for each case?

A. Interface for payments and abstract class for employees.
B. Abstract class for both because interfaces cannot have
   methods with code.
C. Interface for both because interfaces can store an ID
   for each employee.
```


### B01-02

```text
A parent class has this method:

protected Number read()

Which method can a child class use to override it?

A. private Number read()
B. public Integer read()
C. protected Object read()
```


### B01-03

```text
String a = "ab";
String b = new String("ab");

Which statement is true?

A. a.equals(b) returns false.
B. a == b returns true.
C. a != b and a.equals(b) both return true.
```


### B01-04

```text
What does this code print?

String s = "x";
s.concat("y");
System.out.println(s);
```


### B01-05

```text
Several threads use the same StringBuffer.
What does StringBuffer guarantee?

A. The contents cannot change.
B. Checking the length and then calling append() always
   happen as one atomic operation.
C. Each individual call to length() or append()
   is synchronized.
```


### B01-06

```text
You pass a mutable list to this record:

record Team(List<String> names) {}

If you add a name to the original list, team.names()
will show it too.

True or False?
```


### B01-07

```text
Two different keys have the same hash code.
How does a HashMap tell them apart?

A. It checks whether the keys are equal.
B. It replaces the old entry whenever the hash codes match.
C. It compares the stored values.
```


### B01-08

```text
In OpenJDK 8, a HashMap has a capacity of 32.

Enough keys land in one bucket to trigger a request
to turn its linked list into a tree.

What happens first?

A. The map rejects the new key.
B. The map turns the list into a tree immediately.
C. The map grows because its capacity is below 64.
```


### B01-09

```text
If you change a key after adding it to a HashMap,
the map automatically moves the entry when its hash
code changes.

True or False?
```


### B01-10

```text
In a try-with-resources block, the code inside the try
block throws an exception.

Then close() throws another exception.

Which exception does the caller receive?

A. The exception from close(), with the first exception
   suppressed.
B. The exception from the try block, with the close()
   exception suppressed.
C. Neither exception.
```


### B01-11

```text
Declaring count as volatile makes count++ atomic,
so two threads cannot lose an update.

True or False?
```


### B01-12

```text
In a signed JWT, nbf is in the _______
and tells you _______.
```


### B01-13

```text
Two Spring beans implement the same interface.

Only one constructor needs the second bean.

How can you select it without changing what other
classes receive?

A. Add @Qualifier to that constructor parameter.
B. Add @Primary to both beans.
C. Create both objects with new.
```


### B01-14

```text
One SELECT loads 30 orders.

Each order has a different customer.

Reading each customer triggers one more SELECT.

How many SELECT statements run in total?
```


### B01-15

```text
Which PostgreSQL index best supports this query?

SELECT *
FROM orders
WHERE tenant_id = ?
ORDER BY created_at DESC, id DESC
LIMIT 20;

A. A hash index on created_at.
B. An index on id alone.
C. A B-tree index on tenant_id, created_at DESC, id DESC.
```


### B01-16

```text
To see which references keep a large Java object alive,
you can trace its path to a GC root in a _______.
```


### B01-17

```text
You have an unsorted list of workers.

Find the cheapest plumber.

If two plumbers charge the same amount, choose the one
whose email comes first alphabetically.

What is the best worst-case time complexity?

A. O(n) with one pass through the list.
B. O(n log n) because you must sort the list.
C. O(1) even if the list is unsorted.
```


### B01-18

```text
When comparing two Java int values:

(a, b) -> a.cost - b.cost

This always gives the correct order, even for
extreme values.

True or False?
```


### B01-19

```text
You want to check whether an ASCII string reads the
same forward and backward.

Ignore punctuation and letter case.

How much extra space do you need if you avoid copying
the string?

A. O(n) because you must call toCharArray().
B. O(1) using two positions in the string.
C. At least O(log n).
```


### B01-20

```text
For each day, find how many days you have to wait
for a warmer day.

What should you keep in a monotonic stack to calculate
the wait?

A. Only the temperatures in sorted order.
B. The positions of days still waiting for a warmer day.
C. A set of unique temperatures.
```

</details>
