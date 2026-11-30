<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/addEmptyDir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::addEmptyDir

Add an empty directory to the phar archive

# Description

    void Phar::addEmptyDir(string $directory)

With this method, an empty directory is created with path `dirname`. This method is similar to `ZipArchive::addEmptyDir`.

# Parameters

`directory`  
The name of the empty directory to create in the phar archive

# Return Values

no return value, exception is thrown on failure.

# Examples

<div class="example">

<div class="title">

A `Phar::addEmptyDir` example

</div>

```
<?php
try {
    $a = new Phar('/path/to/phar.phar');

    $a->addEmptyDir('/full/path/to/file');
    // demonstrates how this file is stored
    $b = $a['full/path/to/file']->isDir();
} catch (Exception $e) {
    // handle errors here
}
?>

    
```

</div>

# See Also

`PharData::addEmptyDir`, `Phar::addFile`, `Phar::addFromString`
