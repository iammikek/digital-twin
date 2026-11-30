<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-primarykeys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_primarykeys

Gets the primary keys for a table

# Description

    Odbc\Result odbc_primarykeys(Odbc\Connection $odbc, string $catalog, string $schema, string $table)

Returns a result object that can be used to fetch the column names that comprise the primary key for a table.

# Parameters

`odbc`  

`catalog`  

`schema`  

`table`  

# Return Values

The result set has the following columns:

- `TABLE_CAT`

- `TABLE_SCHEM`

- `TABLE_NAME`

- `COLUMN_NAME`

- `KEY_SEQ`

- `PK_NAME`

The result set is ordered by `TABLE_CAT`, `TABLE_SCHEM`, `TABLE_NAME` and `KEY_SEQ`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="odbc-primarykeys.example.basic" class="example">

<div class="title">

List primary Keys of a Column

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$primarykeys = odbc_primarykeys($conn, 'TutorialDB', 'dbo', 'TEST');
while (($row = odbc_fetch_array($primarykeys))) {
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
        [KEY_SEQ] => 1
        [PK_NAME] => PK__TEST__3213E83FE141F843
    )

       

</div>

# See Also

`odbc_tables`, `odbc_foreignkeys`
