<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/busyTimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::busyTimeout

Sets the busy connection handler

# Description

    bool SQLite3::busyTimeout(int $milliseconds)

Sets a busy handler that will sleep until the database is not locked or the timeout is reached.

The busy handler is built into SQLite, so no callback has to be provided. When a statement finds the database locked by another connection, SQLite keeps retrying for up to `milliseconds`. If the database is still locked after that, the statement fails with a `database is locked` error (`SQLITE_BUSY`).

How that failure shows up depends on SQLite3::enableExceptions. With exceptions enabled, an SQLite3Exception is thrown. Otherwise an `E_WARNING` is raised and the method that ran the statement, such as SQLite3::exec or SQLite3::query, returns `false`.

By default no busy handler is set, so a statement fails right away if the database is locked.

# Parameters

`milliseconds`  
The maximum number of milliseconds to wait for a lock. Setting this value to a value less than or equal to zero, will turn off an already set timeout handler.

# Return Values

Returns `true` if the busy timeout was set, . The return value only tells whether the timeout was set. It does not mean that later statements will get the lock in time.
