<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/addEmptyDir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::addEmptyDir

Add an empty directory to the tar/zip archive

# Description

    void PharData::addEmptyDir(string $directory)

With this method, an empty directory is created with path `dirname`. This method is similar to `ZipArchive::addEmptyDir`.

# Parameters

`directory`  
The name of the empty directory to create in the phar archive

# Return Values

no return value, exception is thrown on failure.

# Examples

<div class="example">

<div class="title">

A `PharData::addEmptyDir` example

</div>

```
<?php
try {
    $a = new PharData('/path/to/my.tar');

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

`Phar::addEmptyDir`, `PharData::addFile`, `PharData::addFromString`
