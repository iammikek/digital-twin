<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-tables.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_tables

Get the list of table names stored in a specific data source

# Description

    Odbc\Result odbc_tables(Odbc\Connection $odbc, [string $catalog = null], [string $schema = null], [string $table = null], [string $types = null])

Lists all tables in the requested range.

To support enumeration of qualifiers, owners, and table types, the following special semantics for the `catalog`, `schema`, `table`, and `table_type` are available:

- If `catalog` is a single percent character (%) and `schema` and `table` are empty strings, then the result set contains a list of valid qualifiers for the data source. (All columns except the TABLE_QUALIFIER column contain NULLs.)

- If `schema` is a single percent character (%) and `catalog` and `table` are empty strings, then the result set contains a list of valid owners for the data source. (All columns except the TABLE_OWNER column contain NULLs.)

- If `table_type` is a single percent character (%) and `catalog`, `schema` and `table` are empty strings, then the result set contains a list of valid table types for the data source. (All columns except the TABLE_TYPE column contain NULLs.)

# Parameters

`odbc`  

`catalog`  

`schema`  

`table`  
The name.

`types`  
If `table_type` is not an empty string, it must contain a list of comma-separated values for the types of interest; each value may be enclosed in single quotes (`'`) or unquoted. For example, `'TABLE','VIEW'` or `TABLE, VIEW`. If the data source does not support a specified table type, `odbc_tables` does not return any results for that type.

# Return Values

containing the information .

The result set has the following columns:

- `TABLE_CAT`

- `TABLE_SCHEM`

- `TABLE_NAME`

- `TABLE_TYPE`

- `REMARKS`

The result set is ordered by `TABLE_TYPE`, `TABLE_CAT`, `TABLE_SCHEM` and `TABLE_NAME`.

# Changelog

| Version | Description                                     |
|---------|-------------------------------------------------|
| 8.0.0   | `schema`, `table` and `types` are now nullable. |

# Examples

<div id="odbc-tables.example.basic" class="example">

<div class="title">

List Tables in a Catalog

</div>

```
<?php
$conn = odbc_connect($dsn, $user, $pass);
$tables = odbc_tables($conn, 'SalesOrders', 'dbo', '%', 'TABLE');
while (($row = odbc_fetch_array($tables))) {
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
        [TABLE_TYPE] => TABLE
        [REMARKS] =>
    )

       

</div>

# See Also

`odbc_tableprivileges`, `odbc_columns`, `odbc_specialcolumns`, `odbc_statistics`, `odbc_procedures`
