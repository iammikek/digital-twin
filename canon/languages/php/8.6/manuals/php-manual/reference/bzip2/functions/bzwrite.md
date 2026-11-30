<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzwrite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzwrite

Binary safe bzip2 file write

# Description

    int bzwrite(resource $bz, string $data, [int $length = null])

`bzwrite` writes a string into the given bzip2 file stream.

# Parameters

`bz`  
The file pointer. It must be valid and must point to a file successfully opened by `bzopen`.

`data`  
The written data.

`length`  
If supplied, writing will stop after `length` (uncompressed) bytes have been written or the end of `data` is reached, whichever comes first.

# Return Values

Returns the number of bytes written, or `false` on error.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.0.0   | `length` is nullable now. |

# Examples

<div class="example">

<div class="title">

`bzwrite` example

</div>

```
<?php
$str = "uncompressed data";
$bz = bzopen("/tmp/foo.bz2", "w");
bzwrite($bz, $str, strlen($str));
bzclose($bz);
?>

   
```

</div>

# See Also

bzread

bzopen
