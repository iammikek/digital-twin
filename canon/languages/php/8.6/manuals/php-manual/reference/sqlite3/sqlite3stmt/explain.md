<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/explain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::explain

Returns the explain mode of the statement

# Description

    int SQLite3Stmt::explain()

Returns the explain mode currently set on the statement with SQLite3Stmt::setExplain.

# Parameters

# Return Values

Returns one of `SQLite3Stmt::EXPLAIN_MODE_PREPARED`, `SQLite3Stmt::EXPLAIN_MODE_EXPLAIN`, or `SQLite3Stmt::EXPLAIN_MODE_EXPLAIN_QUERY_PLAN`.

# See Also

SQLite3Stmt::setExplain

SQLite3Stmt::execute

SQLite3Stmt::reset
