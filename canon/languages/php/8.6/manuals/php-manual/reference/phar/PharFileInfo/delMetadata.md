<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/delMetadata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::delMetadata

Deletes the metadata of the entry

# Description

    true PharFileInfo::delMetadata()

Deletes the metadata of the entry, if any.

# Parameters

No parameters.

# Return Values

As with all functionality that modifies the contents of a phar, the [phar.readonly](#ini.phar.readonly) INI variable must be off in order to succeed if the file is within a `Phar` archive. Files within `PharData` archives do not have this restriction.

# Errors/Exceptions

Throws `PharException` if errors occurred while flushing changes to disk, and `BadMethodCallException` if write access is disabled.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::delMetaData` example

</div>

```
<?php
try {
    $a = new Phar('myphar.phar');
    $a['hi'] = 'hi';
    var_dump($a['hi']->delMetadata());
    $a['hi']->setMetadata('there');
    var_dump($a['hi']->delMetadata());
    var_dump($a['hi']->delMetadata());
} catch (Exception $e) {
    // handle errors
}
?>

    
```

    bool(false)
    bool(true)
    bool(false)

        

</div>

# See Also

`PharFileInfo::setMetadata`, `PharFileInfo::hasMetadata`, `PharFileInfo::getMetadata`, `Phar::setMetadata`, `Phar::hasMetadata`, `Phar::getMetadata`
