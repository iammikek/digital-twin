<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-columns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_columns

Lists the column names in specified tables

# Description

    Odbc\Result odbc_columns(Odbc\Connection $odbc, [string $catalog = null], [string $schema = null], [string $table = null], [string $column = null])

Lists all columns in the requested range.

# Parameters

`odbc`  

`catalog`  

`schema`  

`table`  
The table name.

`column`  
The column name.

# Return Values

The result set has the following columns:

- `TABLE_CAT`

- `TABLE_SCHEM`

- `TABLE_NAME`

- `COLUMN_NAME`

- `DATA_TYPE`

- `TYPE_NAME`

- `COLUMN_SIZE`

- `BUFFER_LENGTH`

- `DECIMAL_DIGITS`

- `NUM_PREC_RADIX`

- `NULLABLE`

- `REMARKS`

- `COLUMN_DEF`

- `SQL_DATA_TYPE`

- `SQL_DATETIME_SUB`

- `CHAR_OCTET_LENGTH`

- `ORDINAL_POSITION`

- `IS_NULLABLE`

The result set is ordered by `TABLE_CAT`, `TABLE_SCHEM`, `TABLE_NAME` and `ORDINAL_POSITION`.

# Changelog

| Version | Description                                      |
|---------|--------------------------------------------------|
| 8.0.0   | `schema`, `table` and `column` are now nullable. |

# Examples

<div id="odbc-columns.example.basic" class="example">

<div class="title">

List Columns of a Table

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$columns = odbc_columns($conn, 'TutorialDB', 'dbo', 'test', '%');
while (($row = odbc_fetch_array($columns))) {
    print_r($row);
    break; // further rows omitted for brevity
}
?>

   
```

    Array
    (
        [TABLE_CAT] => TutorialDB
        [TABLE_SCHEM] => dbo
        [TABLE_NAME] => TEST
        [COLUMN_NAME] => id
        [DATA_TYPE] => 4
        [TYPE_NAME] => int
        [COLUMN_SIZE] => 10
        [BUFFER_LENGTH] => 4
        [DECIMAL_DIGITS] => 0
        [NUM_PREC_RADIX] => 10
        [NULLABLE] => 0
        [REMARKS] =>
        [COLUMN_DEF] =>
        [SQL_DATA_TYPE] => 4
        [SQL_DATETIME_SUB] =>
        [CHAR_OCTET_LENGTH] =>
        [ORDINAL_POSITION] => 1
        [IS_NULLABLE] => NO
    )

       

</div>

# See Also

`odbc_columnprivileges`, `odbc_procedurecolumns`
