<!-- Source: PHP Documentation, php/doc-en, reference/sqlite3/sqlite3/version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SQLite3::version

Returns the SQLite3 library version as a string constant and as a number

# Description

    array SQLite3::version()

Returns the SQLite3 library version as a string constant and as a number.

# Parameters

# Return Values

Returns an associative array with the keys "versionString" and "versionNumber".

# Examples

<div class="example">

<div class="title">

`SQLite3::version` example

</div>

```
<?php
print_r(SQLite3::version());
?>

    
```

    Array
    (
        [versionString] => 3.5.9
        [versionNumber] => 3005009
    )

        

</div>
