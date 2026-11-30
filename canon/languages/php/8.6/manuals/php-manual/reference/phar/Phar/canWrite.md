<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/canWrite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::canWrite

Returns whether phar extension supports writing and creating phars

# Description

    bool Phar::canWrite()

This static method determines whether write access has been disabled in the system php.ini via the [phar.readonly](#ini.phar.readonly) ini variable.

# Parameters

# Return Values

`true` if write access is enabled, `false` if it is disabled.

# Examples

<div class="example">

<div class="title">

A `Phar::canWrite` example

</div>

```
<?php
if (Phar::canWrite()) {
    file_put_contents('phar://myphar.phar/file.txt', 'hi there');
}
?>

    
```

</div>

# See Also

[phar.readonly](#ini.phar.readonly), `Phar::isWritable`
