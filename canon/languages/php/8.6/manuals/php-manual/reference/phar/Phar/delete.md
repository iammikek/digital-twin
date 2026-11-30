<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::delete

Delete a file within a phar archive

# Description

    true Phar::delete(string $localName)

Delete a file within an archive. This is the functional equivalent of calling `unlink` on the stream wrapper equivalent, as shown in the example below.

# Parameters

`localName`  
Path within an archive to the file to delete.

# Return Values

# Errors/Exceptions

Throws `PharException` if errors occur while flushing changes to disk.

# Examples

<div class="example">

<div class="title">

A `Phar::delete` example

</div>

```
<?php
try {
    $phar = new Phar('myphar.phar');
    $phar->delete('unlink/me.php');
    // this is equivalent to:
    unlink('phar://myphar.phar/unlink/me.php');
} catch (Exception $e) {
    // handle errors
}
?>

    
```

</div>

# See Also

`PharData::delete`, `Phar::unlinkArchive`
