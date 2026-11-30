<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_info

Get information about the most recent query

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_info
>
> </div>

# Description

    string mysql_info([resource $link_identifier = NULL])

Returns detailed information about the last query.

# Parameters

# Return Values

Returns information about the statement on success, or `false` on failure. See the example below for which statements provide information, and what the returned value may look like. Statements that are not listed will return `false`.

# Examples

<div class="example">

<div class="title">

Relevant MySQL Statements

</div>

Statements that return string values. The numbers are only for illustrating purpose; their values will correspond to the query.

```
INSERT INTO ... SELECT ...
String format: Records: 23 Duplicates: 0 Warnings: 0
INSERT INTO ... VALUES (...),(...),(...)...
String format: Records: 37 Duplicates: 0 Warnings: 0
LOAD DATA INFILE ...
String format: Records: 42 Deleted: 0 Skipped: 0 Warnings: 0
ALTER TABLE
String format: Records: 60 Duplicates: 0 Warnings: 0
UPDATE
String format: Rows matched: 65 Changed: 65 Warnings: 0

   
```

</div>

# Notes

> [!NOTE]
> `mysql_info` returns a non-`false` value for the INSERT ... VALUES statement only if multiple value lists are specified in the statement.

# See Also

mysql_affected_rows

mysql_insert_id

mysql_stat
