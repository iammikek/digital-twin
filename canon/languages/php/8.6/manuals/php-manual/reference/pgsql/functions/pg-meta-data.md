<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-meta-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_meta_data

Get meta data for table

# Description

    array pg_meta_data(PgSql\Connection $connection, string $table_name, [bool $extended = false])

`pg_meta_data` returns table definition for `table_name` as an array.

# Parameters

`connection`  

`table_name`  
The name of the table.

`extended`  
Flag for returning extended meta data. Default to `false`.

# Return Values

An `array` of the table definition, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Getting table metadata

</div>

```
<?php
  $dbconn = pg_connect("dbname=publisher") or die("Could not connect");

  $meta = pg_meta_data($dbconn, 'authors');
  if (is_array($meta)) {
      echo '<pre>';
      var_dump($meta);
      echo '</pre>';
  }
?>

    
```

    array(3) {
    ["author"]=>
    array(5) {
      ["num"]=>
      int(1)
      ["type"]=>
      string(7) "varchar"
      ["len"]=>
      int(-1)
      ["not null"]=>
      bool(false)
      ["has default"]=>
      bool(false)
    }
    ["year"]=>
    array(5) {
      ["num"]=>
      int(2)
      ["type"]=>
      string(4) "int2"
      ["len"]=>
      int(2)
      ["not null"]=>
      bool(false)
      ["has default"]=>
      bool(false)
    }
    ["title"]=>
    array(5) {
      ["num"]=>
      int(3)
      ["type"]=>
      string(7) "varchar"
      ["len"]=>
      int(-1)
      ["not null"]=>
      bool(false)
      ["has default"]=>
      bool(false)
    }
    }

        

</div>

# See Also

`pg_convert`
