<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzcompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzcompress

Compress a string

# Description

    string gzcompress(string $data, [int $level = -1], [int $encoding = ZLIB_ENCODING_DEFLATE])

This function compresses the given string using the `ZLIB` data format.

For details on the ZLIB compression algorithm see the document "[ZLIB Compressed Data Format Specification version 3.3](https://datatracker.ietf.org/doc/html/rfc1950)" (RFC 1950).

> [!NOTE]
> This is *not* the same as gzip compression, which includes some header data. See `gzencode` for gzip compression.

# Parameters

`data`  
The data to compress.

`level`  
The level of compression. Can be given as 0 for no compression up to 9 for maximum compression.

If -1 is used, the default compression of the zlib library is used which is 6.

`encoding`  
One of `ZLIB_ENCODING_*` constants.

# Return Values

The compressed string or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

`gzcompress` example

</div>

```
<?php
$compressed = gzcompress('Compress me', 9);
echo $compressed;
?>

    
```

</div>

# See Also

`gzdeflate`, `gzinflate`, `gzuncompress`, `gzencode`
