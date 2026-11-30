<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzdeflate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzdeflate

Deflate a string

# Description

    string gzdeflate(string $data, [int $level = -1], [int $encoding = ZLIB_ENCODING_RAW])

This function compresses the given string using the `DEFLATE` data format.

For details on the DEFLATE compression algorithm see the document "[DEFLATE Compressed Data Format Specification version 1.3](https://datatracker.ietf.org/doc/html/rfc1951)" (RFC 1951).

# Parameters

`data`  
The data to deflate.

`level`  
The level of compression. Can be given as 0 for no compression up to 9 for maximum compression. If not given, the default compression level will be the default compression level of the zlib library.

`encoding`  
One of `ZLIB_ENCODING_*` constants.

# Return Values

The deflated string or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

`gzdeflate` example

</div>

```
<?php
$compressed = gzdeflate('Compress me', 9);
echo $compressed;
?>

    
```

</div>

# See Also

`gzinflate`, `gzcompress`, `gzuncompress`, `gzencode`
