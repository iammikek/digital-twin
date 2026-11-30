<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/readonly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::readOnly

Returns whether a statement is definitely read only

# Description

    bool SQLite3Stmt::readOnly()

Returns whether a statement is definitely read only. A statement is considered read only, if it makes no *direct* changes to the content of the database file. Note that user defined SQL functions might change the database *indirectly* as a side effect.

# Parameters

# Return Values

Returns `true` if a statement is definitely read only, `false` otherwise.
