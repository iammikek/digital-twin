<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-add-record.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_add_record

Adds a record to a database

# Description

    bool dbase_add_record(resource $database, array $data)

Adds the given data to the database.

# Parameters

`database`  
The database resource, returned by `dbase_open` or `dbase_create`.

`data`  
An indexed array of data. The number of items must be equal to the number of fields in the database, otherwise `dbase_add_record` will fail.

> [!NOTE]
> If you're using `dbase_get_record` return value for this parameter, remember to reset the key named `deleted`.

# Return Values

# Changelog

| Version          | Description                                         |
|------------------|-----------------------------------------------------|
| PECL dbase 7.0.0 | `database` is now a `resource` instead of an `int`. |

# Examples

<div class="example">

<div class="title">

Inserting a record in a dBase database

</div>

```
<?php

// open in read-write mode
$db = dbase_open('/tmp/test.dbf', 2);

if ($db) {
  dbase_add_record($db, array(
      date('Ymd'), 
      'Maxim Topolov', 
      '23', 
      'max@example.com',
      'T'));   
  dbase_close($db);
}

?>

    
```

</div>

# See Also

`dbase_delete_record`, `dbase_replace_record`
