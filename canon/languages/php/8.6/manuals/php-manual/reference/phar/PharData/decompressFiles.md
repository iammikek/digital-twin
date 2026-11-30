<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/decompressFiles.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::decompressFiles

Decompresses all files in the current zip archive

# Description

    true PharData::decompressFiles()

For tar-based archives, this method throws a `BadMethodCallException`, as compression of individual files within a tar archive is not supported by the file format. Use `PharData::compress` to compress an entire tar-based archive.

For Zip-based archives, this method decompresses all files in the archive. The [zlib](#ref.zlib) or [bzip2](#ref.bzip2) extensions must be enabled to take advantage of this feature if any files are compressed using bzip2/zlib compression.

# Parameters

# Return Values

# Errors/Exceptions

Throws `BadMethodCallException` if the [zlib](#ref.zlib) extension is not available, or if any files are compressed using bzip2 compression and the [bzip2](#ref.bzip2) extension is not enabled.

# Examples

<div class="example">

<div class="title">

A `PharData::decompressFiles` example

</div>

```
<?php
$p = new PharData('/path/to/my.zip');
$p['myfile.txt'] = 'hi';
$p['myfile2.txt'] = 'hi';
$p->compressFiles(Phar::GZ);
foreach ($p as $file) {
    var_dump($file->getFileName());
    var_dump($file->isCompressed());
    var_dump($file->isCompressed(Phar::BZ2));
    var_dump($file->isCompressed(Phar::GZ));
}
$p->decompressFiles();
foreach ($p as $file) {
    var_dump($file->getFileName());
    var_dump($file->isCompressed());
    var_dump($file->isCompressed(Phar::BZ2));
    var_dump($file->isCompressed(Phar::GZ));
}
?>

    
```

    string(10) "myfile.txt"
    int(4096)
    bool(false)
    bool(true)
    string(11) "myfile2.txt"
    int(4096)
    bool(false)
    bool(true)
    string(10) "myfile.txt"
    bool(false)
    bool(false)
    bool(false)
    string(11) "myfile2.txt"
    bool(false)
    bool(false)
    bool(false)

        

</div>

# See Also

`PharFileInfo::getCompressedSize`, `PharFileInfo::isCompressed`, `PharFileInfo::compress`, `PharFileInfo::decompress`, `Phar::canCompress`, `Phar::isCompressed`, `PharData::compressFiles`, `Phar::getSupportedCompression`, `PharData::compress`, `PharData::decompress`
