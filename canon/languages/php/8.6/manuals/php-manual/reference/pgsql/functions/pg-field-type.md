<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_type

Returns the type name for the corresponding field number

# Description

    string pg_field_type(PgSql\Result $result, int $field)

`pg_field_type` returns a string containing the base type name of the given `field` in the given `result` instance.

> [!NOTE]
> If the field uses a PostgreSQL domain (rather than a basic type), it is the name of the domain's underlying type that is returned, rather than the name of the domain itself.

> [!NOTE]
> This function used to be called `pg_fieldtype`.

# Parameters

`result`  

`field`  
Field number, starting from 0.

# Return Values

A `string` containing the base name of the field's type.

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

  echo "Title field type: ", pg_field_type($res, 0);
?>

    
```

    Title field type: varchar

        

</div>

# See Also

`pg_field_prtlen`, `pg_field_name`, `pg_field_type_oid`
