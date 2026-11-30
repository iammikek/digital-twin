<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-table.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_table

Returns the name or oid of the tables field

# Description

    string pg_field_table(PgSql\Result $result, int $field, [bool $oid_only = false])

`pg_field_table` returns the name of the table that field belongs to, or the table's oid if `oid_only` is `true`.

# Parameters

`result`  

`field`  
Field number, starting from 0.

`oid_only`  
By default the tables name that field belongs to is returned but if `oid_only` is set to `true`, then the oid will instead be returned.

# Return Values

On success either the fields table name or oid, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Getting table information about a field

</div>

```
<?php
$dbconn = pg_connect("dbname=publisher") or die("Could not connect");

$res = pg_query($dbconn, "SELECT bar FROM foo");

echo pg_field_table($res, 0);
echo pg_field_table($res, 0, true);

$res = pg_query($dbconn, "SELECT version()");
var_dump(pg_field_table($res, 0));
?>

    
```

    foo
    14379580

    bool(false)

        

</div>

# Notes

> [!NOTE]
> Returning the oid is much faster than returning the table name because fetching the table name requires a query to the database system table.

# See Also

`pg_field_name`, `pg_field_type`
