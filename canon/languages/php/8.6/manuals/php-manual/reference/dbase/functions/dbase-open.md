<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_open

Opens a database

# Description

    resource dbase_open(string $path, int $mode)

`dbase_open` opens a dBase database with the given access mode.

# Parameters

`path`  
The path of the database. It can be a relative or absolute path to the file where dBase will store your data.

`mode`  
An integer which correspond to those for the `open()` system call (Typically 0 means read-only, 1 means write-only, and 2 means read and write).

> [!NOTE]
> You can't open a dBase file in write-only mode as the function will fail to read the headers information and thus you can't use 1 as `mode`.

As of dbase 7.0.0 you can use `DBASE_RDONLY` and `DBASE_RDWR`, respectively, to specify the `mode`.

# Return Values

Returns a database resource on success, .

# Changelog

| Version | Description |
|----|----|
| PECL dbase 7.0.0 | The return value is now a `resource` instead of an `int`. |

# Examples

<div class="example">

<div class="title">

Opening a dBase database file

</div>

```
<?php

// open in read-only mode
$db = dbase_open('/tmp/test.dbf', 0);

if ($db) {
  // read some data ..
  
  dbase_close($db);
}

?>

    
```

</div>

# See Also

`dbase_create`, `dbase_close`
