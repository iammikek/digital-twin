<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::reset

mysqli_stmt_reset

Resets a prepared statement

# Description

    bool mysqli_stmt::reset()

    bool mysqli_stmt_reset(mysqli_stmt $statement)

Resets a prepared statement on client and server to the state after prepare.

It resets the statement on the server, data sent using `mysqli_stmt_send_long_data`, unbuffered result sets and current errors. It does not clear bindings or stored result sets. Stored result sets will be cleared when executing the prepared statement (or closing it).

To prepare a statement with another query use function `mysqli_stmt_prepare`.

# Parameters

# Return Values

# See Also

`mysqli_prepare`
