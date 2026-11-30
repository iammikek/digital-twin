<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/zlib-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zlib_encode

Compress data with the specified encoding

# Description

    string zlib_encode(string $data, int $encoding, [int $level = -1])

Compress data with the specified encoding.

# Parameters

`data`  
The data to compress.

`encoding`  
The compression algorithm. Either `ZLIB_ENCODING_RAW`, `ZLIB_ENCODING_DEFLATE` or `ZLIB_ENCODING_GZIP`.

`level`  

# Return Values

# Examples

<div id="zlib-encode.example.basic" class="example">

<div class="title">

`zlib_encode` example

</div>

```
<?php
$str = 'hello world';
$enc = zlib_encode($str, ZLIB_ENCODING_DEFLATE);
echo bin2hex($enc);
?>

   
```

    789ccb48cdc9c95728cf2fca4901001a0b045d

       

</div>

# See Also

zlib_decode
