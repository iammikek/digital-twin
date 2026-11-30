<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::delete

Delete a file within a tar/zip archive

# Description

    true PharData::delete(string $localName)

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

A `PharData::delete` example

</div>

```
<?php
try {
    $phar = new PharData('myphar.zip');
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

`Phar::delete`
