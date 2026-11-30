<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzinflate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzinflate

Inflate a deflated string

# Description

    string gzinflate(string $data, [int $max_length = 0])

This function inflates a deflated string.

# Parameters

`data`  
The data compressed by `gzdeflate`.

`max_length`  
The maximum length of decoded data.

# Return Values

The original uncompressed data or `false` on error.

# Errors/Exceptions

Throws a ValueError if `max_length` is negative. If `data` is not valid compressed data, or the uncompressed data is too large for `max_length` when it is not `0`, an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `max_length` is negative. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`gzinflate` example

</div>

```
<?php
$compressed   = gzdeflate('Compress me', 9);
$uncompressed = gzinflate($compressed);
echo $uncompressed;
?>

    
```

</div>

# See Also

`gzdeflate`, `gzcompress`, `gzuncompress`, `gzencode`
