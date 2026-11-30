<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/setexplain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::setExplain

Changes the explain mode of the statement

# Description

    bool SQLite3Stmt::setExplain(int $mode)

Changes the explain mode of the statement, so that it behaves as if its SQL was prefixed with `EXPLAIN` or `EXPLAIN QUERY PLAN`, or as an ordinary statement again.

# Parameters

`mode`  
One of `SQLite3Stmt::EXPLAIN_MODE_PREPARED`, `SQLite3Stmt::EXPLAIN_MODE_EXPLAIN`, or `SQLite3Stmt::EXPLAIN_MODE_EXPLAIN_QUERY_PLAN`.

# Return Values

# Errors/Exceptions

A ValueError is thrown if `mode` is not one of the `SQLite3Stmt::EXPLAIN_MODE_*` constants.

# See Also

SQLite3Stmt::explain

SQLite3Stmt::execute
