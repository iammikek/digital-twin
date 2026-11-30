<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-numfields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_numfields

Gets the number of fields of a database

# Description

    int dbase_numfields(resource $database)

Gets the number of fields (columns) in the specified database.

> [!NOTE]
> Field numbers are between 0 and `dbase_numfields($db)-1`, while record numbers are between 1 and `dbase_numrecords($db)`.

# Parameters

`database`  
The database resource, returned by `dbase_open` or `dbase_create`.

# Return Values

The number of fields in the database, or `false` if an error occurs.

# Changelog

| Version          | Description                                         |
|------------------|-----------------------------------------------------|
| PECL dbase 7.0.0 | `database` is now a `resource` instead of an `int`. |

# Examples

<div class="example">

<div class="title">

`dbase_numfields` Example

</div>

```
<?php

$rec = dbase_get_record($db, $recno);
$nf  = dbase_numfields($db);
for ($i = 0; $i < $nf; $i++) {
  echo $rec[$i], "\n";
}

?>

    
```

</div>

# See Also

`dbase_numrecords`
