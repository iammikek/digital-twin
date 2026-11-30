<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-procedures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_procedures

Get the list of procedures stored in a specific data source

# Description

    Odbc\Result odbc_procedures(Odbc\Connection $odbc, [string $catalog = null], [string $schema = null], [string $procedure = null])

Lists all procedures in the requested range.

# Parameters

`odbc`  

`catalog`  

`schema`  

`procedure`  
The name.

# Return Values

containing the information.

The result set has the following columns:

- `PROCEDURE_CAT`

- `PROCEDURE_SCHEM`

- `PROCEDURE_NAME`

- `NUM_INPUT_PARAMS`

- `NUM_OUTPUT_PARAMS`

- `NUM_RESULT_SETS`

- `REMARKS`

- `PROCEDURE_TYPE`

The result set is ordered by `PROCEDURE_CAT`, `PROCEDURE_SCHEMA` and `PROCEDURE_NAME`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Prior to this version, the function could only be called with either one or four arguments. |

# Examples

<div id="odbc-procedures.example.basic" class="example">

<div class="title">

List stored Procedures of a Database

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$procedures = odbc_procedures($conn, $catalog, $schema, '%');
while (($row = odbc_fetch_array($procedures))) {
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
        [NUM_INPUT_PARAMS] => -1
        [NUM_OUTPUT_PARAMS] => -1
        [NUM_RESULT_SETS] => -1
        [REMARKS] =>
        [PROCEDURE_TYPE] => 2
    )

       

</div>

# See Also

`odbc_procedurecolumns`, `odbc_tables`
