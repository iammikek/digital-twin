<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzwrite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzwrite

Binary-safe gz-file write

# Description

    int gzwrite(resource $stream, string $data, [int $length = null])

`gzwrite` writes the contents of `data` to the given gz-file.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

`data`  
The string to write.

`length`  
The number of uncompressed bytes to write. If supplied, writing will stop after `length` (uncompressed) bytes have been written or the end of `data` is reached, whichever comes first.

# Return Values

Returns the number of (uncompressed) bytes written to the given gz-file stream, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `length` is nullable now; previously, the default was `0`. |
| 7.4.0 | This functions returns `false` on failure now; previously `0` was returned. |

# Examples

<div class="example">

<div class="title">

`gzwrite` example

</div>

```
<?php
$string = 'Some information to compress';
$gz = gzopen('somefile.gz','w9');
gzwrite($gz, $string);
gzclose($gz);
?>

    
```

</div>

# See Also

`gzread`, `gzopen`
