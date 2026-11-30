<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::clear

Clears all current bound parameters

# Description

    bool SQLite3Stmt::clear()

Clears all current bound parameters (sets them to `null`).

> [!CAUTION]
> This method needs to be used with SQLite3Stmt::reset. If used alone, any call to SQLite3Stmt::bindValue or SQLite3Stmt::bindParam will be of no effect and all bound parameters will have the `null` value.

# Parameters

# Return Values

Returns `true` on successful clearing of bound parameters, `false` on failure.
