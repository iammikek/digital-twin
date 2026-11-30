<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-type-oid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_type_oid

Returns the type ID (OID) for the corresponding field number

# Description

    string pg_field_type_oid(PgSql\Result $result, int $field)

`pg_field_type_oid` returns an integer containing the OID of the base type of the given `field` in the given `result` instance.

You can get more information about the field type by querying PostgreSQL's `pg_type` system table using the OID obtained with this function. The PostgreSQL `format_type` function will convert a type OID into an SQL standard type name.

> [!NOTE]
> If the field uses a PostgreSQL domain (rather than a basic type), it is the OID of the domain's underlying type that is returned, rather than the OID of the domain itself.

# Parameters

`result`  

`field`  
Field number, starting from 0.

# Return Values

The OID of the field's base type.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Getting information about fields

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");

  // Assume 'title' is a varchar type
  $res = pg_query($dbconn, "select title from authors where author = 'Orwell'");

  echo "Title field type OID: ", pg_field_type_oid($res, 0);
?>

    
```

    Title field type OID: 1043

        

</div>

# See Also

`pg_field_type`, `pg_field_prtlen`, `pg_field_name`
