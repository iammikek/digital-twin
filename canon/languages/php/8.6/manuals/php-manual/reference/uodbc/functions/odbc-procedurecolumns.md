<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-procedurecolumns.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_procedurecolumns

Retrieve information about parameters to procedures

# Description

    Odbc\Result odbc_procedurecolumns(Odbc\Connection $odbc, [string $catalog = null], [string $schema = null], [string $procedure = null], [string $column = null])

Retrieve information about parameters to procedures.

# Parameters

`odbc`  

`catalog`  

`schema`  

`procedure`  
The proc.

`column`  
The column.

# Return Values

Returns the list of input and output parameters, as well as the columns that make up the result set for the specified procedures.

The result set has the following columns:

- `PROCEDURE_CAT`

- `PROCEDURE_SCHEM`

- `PROCEDURE_NAME`

- `COLUMN_NAME`

- `COLUMN_TYPE`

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

The result set is ordered by `PROCEDURE_CAT`, `PROCEDURE_SCHEM`, `PROCEDURE_NAME` and `COLUMN_TYPE`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Prior to this version, the function could only be called with either one or five arguments. |

# Examples

<div id="odbc-procedurecolumns.example.basic" class="example">

<div class="title">

List Columns of a stored Procedure

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$columns = odbc_procedurecolumns($conn, 'TutorialDB', 'dbo', 'GetEmployeeSalesYTD;1', '%');
while (($row = odbc_fetch_array($columns))) {
    print_r($row);
    break; // further rows omitted for brevity
}
?>

   
```

    Array
    (
        [PROCEDURE_CAT] => TutorialDB
        [PROCEDURE_SCHEM] => dbo
        [PROCEDURE_NAME] => GetEmployeeSalesYTD;1
        [COLUMN_NAME] => @SalesPerson
        [COLUMN_TYPE] => 1
        [DATA_TYPE] => -9
        [TYPE_NAME] => nvarchar
        [COLUMN_SIZE] => 50
        [BUFFER_LENGTH] => 100
        [DECIMAL_DIGITS] =>
        [NUM_PREC_RADIX] =>
        [NULLABLE] => 1
        [REMARKS] =>
        [COLUMN_DEF] =>
        [SQL_DATA_TYPE] => -9
        [SQL_DATETIME_SUB] =>
        [CHAR_OCTET_LENGTH] => 100
        [ORDINAL_POSITION] => 1
        [IS_NULLABLE] => YES
    )

       

</div>

# See Also

`odbc_columns`
