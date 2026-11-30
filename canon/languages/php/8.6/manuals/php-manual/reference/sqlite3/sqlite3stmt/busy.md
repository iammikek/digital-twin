<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3stmt/busy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Stmt::busy

Returns whether the statement has been fetched but not yet completed

# Description

    bool SQLite3Stmt::busy()

Returns whether the statement is busy, i.e. it has been started with SQLite3Stmt::execute and has rows remaining to be fetched, but has not yet been completed or reset.

# Parameters

# Return Values

Returns `true` if the statement has been executed and still has rows to fetch, `false` otherwise.

# Changelog

| Version | Description            |
|---------|------------------------|
| 8.5.0   | This method was added. |

# See Also

SQLite3Stmt::execute

SQLite3Stmt::reset

SQLite3Stmt::close
