<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-tableprivileges.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_tableprivileges

Lists tables and the privileges associated with each table

# Description

    Odbc\Result odbc_tableprivileges(Odbc\Connection $odbc, string $catalog, string $schema, string $table)

Lists tables in the requested range and the privileges associated with each table.

# Parameters

`odbc`  

`catalog`  

`schema`  

`table`  
The name.

# Return Values

The result set has the following columns:

- `TABLE_CAT`

- `TABLE_SCHEM`

- `TABLE_NAME`

- `GRANTOR`

- `GRANTEE`

- `PRIVILEGE`

- `IS_GRANTABLE`

The result set is ordered by `TABLE_CAT`, `TABLE_SCHEM`, `TABLE_NAME`, `PRIVILEGE` and `GRANTEE`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="odbc-tableprivileges.example.basic" class="example">

<div class="title">

List Privileges of a Table

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$privileges = odbc_tableprivileges($conn, 'SalesOrders', 'dbo', 'Orders');
while (($row = odbc_fetch_array($privileges))) {
    print_r($row);
    break; // further rows omitted for brevity
}
?>

   
```

    Array
    (
        [TABLE_CAT] => SalesOrders
        [TABLE_SCHEM] => dbo
        [TABLE_NAME] => Orders
        [GRANTOR] => dbo
        [GRANTEE] => dbo
        [PRIVILEGE] => DELETE
        [IS_GRANTABLE] => YES
    )

       

</div>

# See Also

`odbc_tables`
