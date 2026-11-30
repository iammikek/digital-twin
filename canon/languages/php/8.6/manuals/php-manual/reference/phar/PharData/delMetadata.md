<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/delMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::delMetadata

Deletes the global metadata of a zip archive

# Description

    true PharData::delMetadata()

Deletes the global metadata of the zip archive

# Parameters

# Return Values

# Errors/Exceptions

Throws `PharException` if errors occur while flushing changes to disk.

# Examples

<div class="example">

<div class="title">

A `PharData::delMetaData` example

</div>

```
<?php
try {
    $phar = new PharData('myphar.zip');
    var_dump($phar->getMetadata());
    $phar->setMetadata("hi there");
    var_dump($phar->getMetadata());
    $phar->delMetadata();
    var_dump($phar->getMetadata());
} catch (Exception $e) {
    // handle errors
}
?>

    
```

    NULL
    string(8) "hi there"
    NULL

        

</div>

# See Also

`Phar::delMetadata`
