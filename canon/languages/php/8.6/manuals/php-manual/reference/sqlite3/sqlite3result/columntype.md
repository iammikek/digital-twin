<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3result/columntype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Result::columnType

Returns the type of the nth column

# Description

    int SQLite3Result::columnType(int $column)

Returns the type of the column identified by `column`.

# Parameters

`column`  
The numeric zero-based index of the column.

# Return Values

Returns the data type index of the column identified by `column` (one of `SQLITE3_INTEGER`, `SQLITE3_FLOAT`, `SQLITE3_TEXT`, `SQLITE3_BLOB`, or `SQLITE3_NULL`), or `false` if the column does not exist.
