<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3result/columnname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3Result::columnName

Returns the name of the nth column

# Description

    string SQLite3Result::columnName(int $column)

Returns the name of the column specified by the `column`. Note that the name of a result column is the value of the `AS` clause for that column, if there is an `AS` clause. If there is no `AS` clause then the name of the column is unspecified and may change from one release of libsqlite3 to the next.

# Parameters

`column`  
The numeric zero-based index of the column.

# Return Values

Returns the `string` name of the column identified by `column`, or `false` if the column does not exist.
