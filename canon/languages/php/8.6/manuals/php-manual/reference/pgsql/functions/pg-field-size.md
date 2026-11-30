<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_size

Returns the internal storage size of the named field

# Description

    int pg_field_size(PgSql\Result $result, int $field)

`pg_field_size` returns the internal storage size (in bytes) of the field number in the given PostgreSQL `result`.

> [!NOTE]
> This function used to be called `pg_fieldsize`.

# Parameters

`result`  

`field`  
Field number, starting from 0.

# Return Values

The internal field storage size (in bytes). -1 indicates a variable length field.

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

  $res = pg_query($dbconn, "select * from authors where author = 'Orwell'");
  $i = pg_num_fields($res);
  for ($j = 0; $j < $i; $j++) {
      echo "column $j\n";
      $fieldname = pg_field_name($res, $j);
      echo "fieldname: $fieldname\n";
      echo "printed length: " . pg_field_prtlen($res, $fieldname) . " characters\n";
      echo "storage length: " . pg_field_size($res, $j) . " bytes\n";
      echo "field type: " . pg_field_type($res, $j) . " \n\n";
  }
?>

    
```

    column 0
    fieldname: author
    printed length: 6 characters
    storage length: -1 bytes
    field type: varchar 

    column 1
    fieldname: year
    printed length: 4 characters
    storage length: 2 bytes
    field type: int2 

    column 2
    fieldname: title
    printed length: 24 characters
    storage length: -1 bytes
    field type: varchar 

        

</div>

# See Also

`pg_field_prtlen`, `pg_field_type`
