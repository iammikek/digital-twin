<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzread

Binary-safe gz-file read

# Description

    string gzread(resource $stream, int $length)

`gzread` reads up to `length` bytes from the given gz-file pointer. Reading stops when `length` (uncompressed) bytes have been read or EOF is reached, whichever comes first.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

`length`  
The number of bytes to read.

# Return Values

The data that have been read, .

# Changelog

| Version | Description |
|----|----|
| 7.4.0 | This functions returns `false` on failure now; previously `0` was returned. |

# Examples

<div class="example">

<div class="title">

`gzread` example

</div>

```
<?php
// get contents of a gz-file into a string
$filename = "/usr/local/something.txt.gz";
$zd = gzopen($filename, "r");
$contents = gzread($zd, 10000);
gzclose($zd);
?>

    
```

</div>

# See Also

`gzwrite`, `gzopen`, `gzgets`, `gzgetss`, `gzfile`, `gzpassthru`
