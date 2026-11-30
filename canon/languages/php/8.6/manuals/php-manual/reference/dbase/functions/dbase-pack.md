<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-pack.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_pack

Packs a database

# Description

    bool dbase_pack(resource $database)

Packs the specified database by permanently deleting all records marked for deletion using `dbase_delete_record`. Note that the file will be truncated after successful packing (contrary to dBASE III's PACK command).

# Parameters

`database`  
The database resource, returned by `dbase_open` or `dbase_create`.

# Return Values

# Changelog

| Version          | Description                                         |
|------------------|-----------------------------------------------------|
| PECL dbase 7.0.0 | `database` is now a `resource` instead of an `int`. |

# Examples

<div class="example">

<div class="title">

Emptying a dBase database

</div>

```
<?php

// open in read-write mode
$db = dbase_open('/tmp/test.dbf', 2);

if ($db) {
  $record_numbers = dbase_numrecords($db);
  for ($i = 1; $i <= $record_numbers; $i++) {
      dbase_delete_record($db, $i);
  }
  // expunge the database
  dbase_pack($db);
}

?>

    
```

</div>

# See Also

`dbase_delete_record`
