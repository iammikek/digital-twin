<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzgets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzgets

Get line from file pointer

# Description

    string gzgets(resource $stream, [int $length = null])

Gets a (uncompressed) string of up to length - 1 bytes read from the given file pointer. Reading ends when length - 1 bytes have been read, on a newline, or on EOF (whichever comes first).

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

`length`  
The length of data to get.

# Return Values

The uncompressed string, or `false` on error.

# Changelog

| Version | Description                                                   |
|---------|---------------------------------------------------------------|
| 8.0.0   | `length` is nullable now; previously, the default was `1024`. |

# Examples

<div class="example">

<div class="title">

`gzgets` example

</div>

```
<?php
$handle = gzopen('somefile.gz', 'r');
while (!gzeof($handle)) {
   $buffer = gzgets($handle, 4096);
   echo $buffer;
}
gzclose($handle);
?> 

    
```

</div>

# See Also

`gzopen`, `gzgetc`, `gzwrite`
