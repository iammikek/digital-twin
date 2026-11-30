<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-field-num.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_field_num

Returns the field number of the named field

# Description

    int pg_field_num(PgSql\Result $result, string $field)

`pg_field_num` will return the number of the field number that corresponds to the `field` in the given `result` instance.

> [!NOTE]
> This function used to be called `pg_fieldnum`.

# Parameters

`result`  

`field`  
The name of the field. The given name is treated like an identifier in an SQL command, that is, it is downcased unless double-quoted.

# Return Values

The field number (numbered from 0), or -1 on error.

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

  $res = pg_query($dbconn, "select author, year, title from authors where author = 'Orwell'");
  
  echo "Column 'title' is field number: ", pg_field_num($res, 'title');
?>

    
```

    Column 'title' is field number: 2

        

</div>

# See Also

`pg_field_name`
