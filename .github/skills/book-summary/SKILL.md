---
name: book-summary
description: Summarize the book collection from JSON as a sorted Markdown table, including read status and data issues
---

# Book Summary

When asked to summarize a book collection, read the JSON file the user
references and report its contents without changing the file.

## Output

1. Make a Markdown table with the columns Title, Author, Year, and Status.
2. Sort books with valid publication years oldest first. Put records with
   missing or invalid years after them and flag the issue.
3. Use ✅ for books where `read` is `true` and ❌ for books where it is `false`.
4. Show a clear placeholder such as `Missing` for absent values.
5. Include the total book count after the table.
6. Call out data issues, such as a missing author or a year that is zero or invalid.

Use the values in the referenced file. Do not invent missing details or silently
omit records with incomplete data.
