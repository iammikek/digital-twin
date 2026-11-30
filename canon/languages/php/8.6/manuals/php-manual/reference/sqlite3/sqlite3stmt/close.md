<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::close

Closes the prepared statement

# Description

    true SQLite3Stmt::close()

Closes the prepared statement.

> [!NOTE]
> Note that all `SQLite3Result`s that have been retrieved by executing this statement will be invalidated when the statement is closed.

# Parameters

# Return Values

# Errors/Exceptions

An Error is thrown if the method is called on an uninitialized object.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This method now throws an Error exception if the object is not correct initialized. Previously, it returned `false`. |
