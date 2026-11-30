<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/openfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::openFile

Gets an SplFileObject object for the file

# Description

    SplFileObject SplFileInfo::openFile([string $mode = "r"], [bool $useIncludePath = false], [resource $context = null])

Creates an `SplFileObject` `object` of the file. This is useful because `SplFileObject` contains additional methods for manipulating the file whereas `SplFileInfo` is only useful for gaining information, like whether the file is writable.

# Parameters

`mode`  
The mode for opening the file. See the `fopen` documentation for descriptions of possible modes. The default is read only.

`useIncludePath`  

`context`  

# Return Values

The opened file as an `SplFileObject` `object`.

# Errors/Exceptions

A `RuntimeException` if the file cannot be opened (e.g. insufficient access rights).

# Changelog

| Version | Description                |
|---------|----------------------------|
| 8.0.0   | `context` is now nullable. |

# Examples

<div class="example">

<div class="title">

SplFileInfo::openFile example

</div>

```
<?php
$fileinfo = new SplFileInfo('/tmp/foo.txt');

if ($fileinfo->isWritable()) {

    $fileobj = $fileinfo->openFile('a');

    $fileobj->fwrite("appended this sample text");
}
?>

    
```

</div>

# See Also

`SplFileObject`, `stream_context_create`, `fopen`
