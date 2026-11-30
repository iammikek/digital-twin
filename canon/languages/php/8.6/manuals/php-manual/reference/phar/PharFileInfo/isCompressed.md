<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/isCompressed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::isCompressed

Returns whether the entry is compressed

# Description

    bool PharFileInfo::isCompressed([int $compression = null])

This returns whether a file is compressed within a Phar archive with either Gzip or Bzip2 compression.

# Parameters

`compression`  
One of `Phar::GZ` or `Phar::BZ2`, defaults to any compression.

# Return Values

`true` if the file is compressed within the Phar archive, `false` if not.

# Changelog

| Version | Description                    |
|---------|--------------------------------|
| 8.0.0   | `compression` is now nullable. |

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::isCompressed` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['myfile.txt'] = 'hi';
    $p['myfile2.txt'] = 'hi';
    $p['myfile2.txt']->compress(Phar::GZ);
    $file = $p['myfile.txt'];
    $file2 = $p['myfile2.txt'];
    var_dump($file->isCompressed());
    var_dump($file2->isCompressed());
} catch (Exception $e) {
    echo 'Create/modify on phar my.phar failed: ', $e;
}
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::decompress`, `PharFileInfo::compress`, `Phar::decompress`, `Phar::compress`, `Phar::canCompress`, `Phar::isCompressed`, `Phar::getSupportedCompression`, `Phar::decompressFiles`, `Phar::compressFiles`
