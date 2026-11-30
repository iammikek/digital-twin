<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-columnprivileges.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_columnprivileges

Lists columns and associated privileges for the given table

# Description

    Odbc\Result odbc_columnprivileges(Odbc\Connection $odbc, string $catalog, string $schema, string $table, string $column)

Lists columns and associated privileges for the given table.

# Parameters

`odbc`  

`catalog`  

`schema`  

`table`  
The table name.

`column`  
The column name.

# Return Values

This result object can be used to fetch a list of columns and associated privileges.

The result set has the following columns:

- `TABLE_CAT`

- `TABLE_SCHEM`

- `TABLE_NAME`

- `COLUMN_NAME`

- `GRANTOR`

- `GRANTEE`

- `PRIVILEGE`

- `IS_GRANTABLE`

The result set is ordered by `TABLE_CAT`, `TABLE_SCHEM`, `TABLE_NAME`, `COLUMN_NAME` and `PRIVILEGE`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="odbc-columnprivileges.example.basic" class="example">

<div class="title">

List Privileges for a Column

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$privileges = odbc_columnprivileges($conn, 'TutorialDB', 'dbo', 'test', 'id');
while (($row = odbc_fetch_array($privileges))) {
    print_r($row);
    break; // further rows omitted for brevity
}
?>

   
```

    Array
    (
        [TABLE_CAT] => TutorialDB
        [TABLE_SCHEM] => dbo
        [TABLE_NAME] => test
        [COLUMN_NAME] => id
        [GRANTOR] => dbo
        [GRANTEE] => dbo
        [PRIVILEGE] => INSERT
        [IS_GRANTABLE] => YES
    )

       

</div>
