<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::close

mysqli_stmt_close

Closes a prepared statement

# Description

    true mysqli_stmt::close()

    true mysqli_stmt_close(mysqli_stmt $statement)

Closes a prepared statement. `mysqli_stmt_close` also deallocates the statement handle. If the current statement has pending or unread results, this function cancels them so that the next query can be executed.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function now always returns `true`. Previously it returned `false` on failure. |

# See Also

`mysqli_prepare`
