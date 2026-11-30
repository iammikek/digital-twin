<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/addFromString.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::addFromString

Add a file from a string to the tar/zip archive

# Description

    void PharData::addFromString(string $localName, string $contents)

With this method, any string can be added to the tar/zip archive. The file will be stored in the archive with `localname` as its path. This method is similar to `ZipArchive::addFromString`.

# Parameters

`localName`  
Path that the file will be stored in the archive.

`contents`  
The file contents to store

# Return Values

no return value, exception is thrown on failure.

# Examples

<div class="example">

<div class="title">

A `PharData::addFromString` example

</div>

```
<?php
try {
    $a = new PharData('/path/to/my.tar');

    $a->addFromString('path/to/file.txt', 'my simple file');
    $b = $a['path/to/file.txt']->getContent();

    // to add contents from a stream handle for large files, use offsetSet()
    $c = fopen('/path/to/hugefile.bin', 'rb');
    $a['largefile.bin'] = $c;
    fclose($c);
} catch (Exception $e) {
    // handle errors here
}
?>

    
```

</div>

# Notes

# See Also

`PharData::offsetSet`, `Phar::addFromString`, `PharData::addFile`, `PharData::addEmptyDir`
