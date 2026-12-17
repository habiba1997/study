# VAL interview exam · Questions to revisit

25 questions from the November 13 session. Repeated screenshots are combined. The choices are practice options, not an answer key. Select one answer unless the question says to choose all that apply.

## 1. FizzBuzz

Given an integer n, print one line for every integer i from 1 through n. Print FizzBuzz for multiples of both 3 and 5, Fizz for multiples of 3 only, Buzz for multiples of 5 only, and the number otherwise. The displayed upper bound is 2 × 10⁵.

For n = 15 the output is

    1
    2
    Fizz
    4
    Buzz
    Fizz
    7
    8
    Fizz
    Buzz
    11
    Fizz
    13
    14
    FizzBuzz

## 2. REST basics

Which statements about accessing data over a network through a REST API are true? Choose all that apply.

- REST uses client-server interaction. The client sends requests and the server responds.
- REST uses server-server interaction. Both sides can make requests and respond to requests.
- A resource URI should omit actions. Express them through protocol methods such as GET, POST, PUT and DELETE.
- REST responses cannot specify caching information. Caching must be handled by other mechanisms.

## 3. Substring search

Implement `int findSubstrings(char* s)`. Count contiguous substrings in which every character is unique. Count two occurrences separately when their start or end indices differ, even if their contents are identical. Return the integer count.

The input contains 1 to 100,000 lowercase English letters. For `abac`, the answer is 8. The valid substrings are `a`, `b`, `a`, `c`, `ab`, `ba`, `ac` and `bac`. The two single-letter occurrences of a start at indices 0 and 2.

## 4. SQL and NoSQL

Which comparisons are valid? Choose all that apply.

- SQL databases scale horizontally, while NoSQL databases scale vertically.
- SQL databases use tables, while NoSQL databases may use documents, key-value pairs, graphs or wide-column stores.
- SQL databases are better suited to multi-row transactions, while NoSQL databases are better suited to unstructured data such as documents or JSON.

## 5. Contacted customer invoices

Write a MySQL query listing customers and invoices. Keep an invoice only when the user who created it has **never** contacted that particular customer. For each qualifying invoice, count contacts with that customer that started strictly before the invoice was issued. Return the invoice number, customer name and count in ascending invoice-number order. End the query with a semicolon.

The sample labels the count `invoices_count` even though the prompt asks for contacts. The first sample row is for K-Wien with a count of 1.

### Schema

All IDs are integers. Each table has an id primary key. Times are stored as VARCHAR(255).

    customer(id, customer_name, city_id, customer_address, contact_person, email, phone)
    invoice(id, invoice_number, customer_id, user_account_id, total_price,
            time_issued, time_due, time_paid, time_canceled, time_refunded)
    user_account(id, first_name, last_name, user_name, password, email, phone)
    contact(id, user_account_id, customer_id, contact_type_id, contact_outcome_id,
            additional_comment, contact_start_time, contact_end_time)

The customer IDs refer to customer.id. The invoice creator and contact user correspond to user_account.id. The invoice number and additional comment are VARCHAR(255). The total price is DECIMAL(8,2).

When testing, consider a creator who contacted a different customer, a creator who contacted this customer only after issuance, and an invoice with no earlier contacts.

## 6. Good URI design

Which rules are true? Choose all that apply.

- URIs should never change.
- Clients must construct URIs.
- URIs should be short.
- URIs should be case-sensitive.
- Use HTTP verbs instead of operation names in URIs.
- Use spaces in URIs.
- Use redirection when a URI must change.

## 7. The truth about REST

Which statements are true? Choose all that apply.

- REST is platform-dependent.
- REST is language-independent.
- REST can be used even with a firewall.
- REST has no built-in security.
- REST can run over HTTPS.
- Requests and responses are lightweight.

## 8. Time complexity · doubling

What is the time complexity?

    int i, j, k = 0;
    for (i = n / 2; i <= n; i++) {
        for (j = 2; j <= n; j = j * 2) {
            k = k + n / 2;
        }
    }

Choose O(n), O(log n), O(n log n) or O(n²).

## 9. Time complexity · decreasing range

What is the time complexity?

    int a = 0;
    for (i = 0; i < n; i++) {
        for (j = n; j > i; j--) {
            a = a + i + j;
        }
    }

Choose O(n), O(n log n), O(log n) or O(n²).

## 10. Decorator design pattern

Which description identifies Decorator?

- Add functionality to an existing object without altering its structure.
- Treat a group of objects like a single object.
- Hide system complexity behind an interface that clients can use.
- Reduce the number of objects to lower memory use and improve performance.

## 11. Benefits of cloud computing

Which are benefits? Choose all that apply.

- Reduced IT management and maintenance costs
- Scalability
- Better productivity and collaboration
- Data backup and storage
- Automatic updates

## 12. Inorder traversal

What is the inorder traversal of this tree?

        F
       / \
      B   G
     / \   \
    A   D   I
       / \ /
      C  E H

Choose FBADCEGIH, ABCDEFGHI, ACEDBHIGF or ABCDEFGIH.

## 13. Full binary tree

How many leaf nodes does a full binary tree with n internal nodes have?

Choose n + 1, 2n + 1, n − 1 or n².

## 14. Postorder traversal

How many binary trees with three nodes have postorder traversal A, B, C?

Choose 5, 3, 9 or 7.

## 15. Big O notation

What does Big O notation do?

- Identifies the best algorithm for a problem.
- Determines the maximum size of problem a system can solve in a given time.
- Gives a lower bound on the growth rate of an algorithm.
- Gives an upper bound on the growth rate of an algorithm.
- None of the above.

## 16. Binary search

This function should perform binary search. Which line contains an error, if any?

     1  int binarySearch(int arr[], int l, int r, int x)
     2  {
     3      if (r >= l) {
     4          int mid = l + (r - l) / 2;
     5          if (arr[mid] == x)
     6              return mid;
     7          if (arr[mid] > x)
     8              return binarySearch(arr, l, mid + 1, x);
     9
    10          return binarySearch(arr, mid + 1, r, x);
    11      }
    12      return -1;
    13  }

Choose line 4, line 8, line 10 or correct as written.

## 17. String construction

Start with an empty string S. Each operation costs 5 points. You may append any one character or copy any substring ending at the current rightmost character of S and append that copy to S. Operations can be repeated.

What is the minimum cost to construct `abhihibhihi`?

Choose 35, 30, 25 or 20.

## 18. HTML5 features

Which features were introduced in HTML5? Choose all that apply.

- Drag and drop
- Two-dimensional drawing on a web page
- Time media playback
- New semantic elements such as section, article and footer

## 19. Image description lists

Reproduce a description list with two headings. Under Fruits, show Apple, Mango and Guvava. Under Vegetables, show Cabbage and Carrot. Each image is 80 × 60 pixels with its name below it. The spelling Guvava follows the example. Choose all matching versions.

Each variant uses an image with the corresponding filename, such as `<img src="Apple.jpg">`. The repeated markup is condensed below.

- A. Wrap the list in `<dl>`. Put group names in `<dd>` and each image, line break and label in `<dt>`.
- B. Start with `<dt>Fruits</dt>` without an opening dl. Use dd for items. Put breaks before fruit labels but place vegetable labels directly after their images. End with a closing dl.
- C. Wrap in dl. Use dd for both headings and items. Put a line break between each image and label.
- D. Wrap in dl. Use dt for both headings and dd for every item. Each item contains the image, a line break and the label. Separate the groups with a break.
- E. Use dl, dt and dd as in D, but omit the Mango and Carrot labels after their line breaks.

## 20. Predict the HTML output

    <!DOCTYPE html>
    <html><body>
    <p>Tim_Berners-Lee initiated <abbr title="Hyper Text Mark Up Language">HTML</abbr></p>
    <bdo dir="rtl">Learning HTML5 is fun</bdo>
    </body></html>

The first line begins with “Tim_Berners-Lee initiated”. Choose the ending of the first line and the complete second line.

| Option | First line ends with | Second line |
|---|---|---|
| A | HTML | fun is HTML5 Learning |
| B | HTML | gninraeL 5LMTH si nuf |
| C | HTML | nuf si 5LMTH gninraeL |
| D | Hyper Text Mark Up Language | Learning HTML5 is fun |
| E | Hyper Text Mark Up Language | nuf si 5LMTH gninraeL |

## 21. Mailto

Which HTML5 links are valid? Choose all that apply. The addresses below are placeholders.

    A. <a href="mailTo:candidate@example.com?subject=Test&cc=admin@example.com">
    B. <a href="mail:candidate@example.com?subject=Test&cc=admin@example.com">
    C. <a href="mailto:candidate@example.com?subject=Test&cc=admin@example.com">
    D. <a link="mailTo:candidate@example.com?subject=Test&cc=admin@example.com">

## 22. URLs and links

Which statements are **not true**? Choose all that apply.

- A URL can have only Unicode characters when sent over the internet.
- The rel attribute of an anchor defines the relationship between the current and linked documents.
- Blank spaces in a URL are replaced with `%` when transmitted.
- Use `target="_blank"` instead of `target="new"` to open a new tab on every click.

## 23. Object-oriented programming

Which does not come under OOP concepts?

Choose data hiding, message passing, platform independence or data binding.

## 24. CSS3 child element selectors

Which rules correctly select child elements? Choose all that apply.

    A. .table_ul > li { border: 1px solid red }
    B. div span { background: red }
    C. p:first-child { background: red; }
    D. div.one span { color: blue; }

## 25. JavaScript input verifier

Implement `makeInputVerifier(minimum, maximum)` in Node.js. The arguments are integers with minimum ≤ maximum. Return a function named `verify` that takes a single integer inputValue and returns the exact string specified below.

| Condition | Return value |
|---|---|
| inputValue < minimum | Input is less than minimum value |
| minimum ≤ inputValue ≤ maximum | Input is in range |
| inputValue > maximum | Input is more than maximum value |

For bounds 3 and 5, verify(5) returns “Input is in range”, verify(2) returns “Input is less than minimum value” and verify(15) returns “Input is more than maximum value”.

The supplied test harness reads three integers. It passes the first two to makeInputVerifier, calls the returned function with the third and prints the returned string.
