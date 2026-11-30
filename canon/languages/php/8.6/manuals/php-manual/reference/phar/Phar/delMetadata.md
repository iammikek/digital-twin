<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/delMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::delMetadata

Deletes the global metadata of the phar

# Description

    true Phar::delMetadata()

Deletes the global metadata of the phar

# Parameters

# Return Values

# Errors/Exceptions

Throws `PharException` if errors occur while flushing changes to disk.

# Examples

<div class="example">

<div class="title">

A `Phar::delMetaData` example

</div>

```
<?php
try {
    $phar = new Phar('myphar.phar');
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

`Phar::getMetadata`, `Phar::setMetadata`, `Phar::hasMetadata`
