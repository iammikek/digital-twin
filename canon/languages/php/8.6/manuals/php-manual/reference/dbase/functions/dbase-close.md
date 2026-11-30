<!-- Source: PHP Documentation, php/doc-en, reference/dbase/functions/dbase-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dbase_close

Closes a database

# Description

    bool dbase_close(resource $database)

Closes the given database resource.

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

Closing a dBase database file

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

`dbase_open`, `dbase_create`
