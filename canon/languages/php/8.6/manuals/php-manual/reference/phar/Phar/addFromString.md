<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/addFromString.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::addFromString

Add a file from a string to the phar archive

# Description

    void Phar::addFromString(string $localName, string $contents)

With this method, any string can be added to the phar archive. The file will be stored in the archive with `localname` as its path. This method is similar to `ZipArchive::addFromString`.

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

A `Phar::addFromString` example

</div>

```
<?php
try {
    $a = new Phar('/path/to/phar.phar');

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

`Phar::offsetSet`, `PharData::addFromString`, `Phar::addFile`, `Phar::addEmptyDir`
