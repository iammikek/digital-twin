<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_name

Returns the name of a field

# Description

    string pg_field_name(PgSql\Result $result, int $field)

`pg_field_name` returns the name of the field occupying the given `field` in the given `result` instance. Field numbering starts from 0.

> [!NOTE]
> This function used to be called `pg_fieldname`.

# Parameters

`result`  

`field`  
Field number, starting from 0.

# Return Values

The field name.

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

`pg_field_num`
