<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/lastinsertrowid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::lastInsertRowID

Returns the row ID of the most recent INSERT into the database

# Description

    int SQLite3::lastInsertRowID()

Returns the row ID of the most recent INSERT into the database.

# Parameters

# Return Values

Returns the row ID of the most recent INSERT into the database. If no successful INSERTs into rowid tables have ever occurred on this database connection, then SQLite3::lastInsertRowID returns `0`.
