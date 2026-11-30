<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/offsetUnset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::offsetUnset

Remove a file from a phar

# Description

    void Phar::offsetUnset(string $localName)

This is an implementation of the ArrayAccess interface allowing direct manipulation of the contents of a Phar archive using array access brackets. offsetUnset is used for deleting an existing file, and is called by the `unset` language construct.

# Parameters

`localName`  
The filename (relative path) to modify in a Phar.

# Return Values

# Errors/Exceptions

if [phar.readonly](#ini.phar.readonly) is `1`, `BadMethodCallException` is thrown, as modifying a Phar is only allowed when phar.readonly is set to `0`. Throws `PharException` if there are any problems flushing changes made to the Phar archive to disk.

# Examples

<div class="example">

<div class="title">

A `Phar::offsetUnset` example

</div>

```
<?php
$p = new Phar('/path/to/my.phar', 0, 'my.phar');
try {
    // deletes file.txt from my.phar by calling offsetUnset
    unset($p['file.txt']);
} catch (Exception $e) {
    echo 'Could not delete file.txt: ', $e;
}
?>

    
```

</div>

# See Also

`Phar::offsetExists`, `Phar::offsetGet`, `Phar::offsetSet`, `Phar::unlinkArchive`, `Phar::delete`
