<!-- Source: PHP Documentation, php/doc-en, reference/zip/ziparchive/setencryptionname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZipArchive::setEncryptionName

Set the encryption method of an entry defined by its name

# Description

    bool ZipArchive::setEncryptionName(string $name, int $method, [string $password = null])

Set the encryption method of an entry defined by its name.

# Parameters

`name`  
Name of the entry.

`method`  
The encryption method defined by one of the ZipArchive::EM\_ constants.

`password`  
Optional password, default used when missing.

# Return Values

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `password` is now nullable. |

# Examples

This example creates a ZIP file archive `test.zip` and add the file `test.txt` encrypted using the AES 256 method.

<div class="example">

<div class="title">

Archive and encrypt a file

</div>

```
<?php
$zip = new ZipArchive();
if ($zip->open('test.zip', ZipArchive::CREATE) === TRUE) {
    $zip->setPassword('secret');
    $zip->addFile('text.txt');
    $zip->setEncryptionName('text.txt', ZipArchive::EM_AES_256);
    $zip->close();
    echo "Ok\n";
} else {
    echo "KO\n";
}
?>

     
```

</div>

# Notes

> [!NOTE]
> This function is only available if built against libzip ≥ 1.2.0.

# See Also

ZipArchive::setPassword, ZipArchive::setEncryptionIndex
