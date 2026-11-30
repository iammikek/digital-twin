<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/loadextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::loadExtension

Attempts to load an SQLite extension library

# Description

    bool SQLite3::loadExtension(string $name)

Attempts to load an SQLite extension library.

# Parameters

`name`  
The name of the library to load. The library must be located in the directory specified in the configure option sqlite3.extension_dir.

# Return Values

Returns `true` if the extension is successfully loaded, `false` on failure.

# Examples

<div class="example">

<div class="title">

`SQLite3::loadExtension` example

</div>

```
<?php
$db = new SQLite3('mysqlitedb.db');
$db->loadExtension('libagg.so');
?>

    
```

</div>
