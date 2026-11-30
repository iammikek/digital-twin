<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/unlinkArchive.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::unlinkArchive

Completely remove a phar archive from disk and from memory

# Description

    true Phar::unlinkArchive(string $filename)

Removes a phar archive from disk and memory.

# Parameters

`filename`  
The path on disk to the phar archive.

# Return Values

# Errors/Exceptions

`PharException` is thrown if there are any open file pointers to the phar archive, or any existing `Phar`, `PharData`, or `PharFileInfo` objects referring to the phar archive.

# Examples

<div class="example">

<div class="title">

A `Phar::unlinkArchive` example

</div>

```
<?php
// simple usage
Phar::unlinkArchive('/path/to/my.phar');

// more common example:
$p = new Phar('my.phar');
$fp = fopen('phar://my.phar/file.txt', 'r');
// this creates 'my.phar.gz'
$gp = $p->compress(Phar::GZ);
// remove all references to the archive
unset($p);
fclose($fp);
// now remove all traces of the archive
Phar::unlinkArchive('my.phar');
?>

    
```

</div>

# See Also

`Phar::delete`, `Phar::offsetUnset`
