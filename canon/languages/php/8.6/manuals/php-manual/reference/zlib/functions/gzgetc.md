<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzgetc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzgetc

Get character from gz-file pointer

# Description

    string gzgetc(resource $stream)

Returns a string containing a single (uncompressed) character read from the given gz-file pointer.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

The uncompressed character or `false` on EOF (unlike `gzeof`).

# Examples

<div class="example">

<div class="title">

`gzgetc` example

</div>

```
<?php
$gz = gzopen('somefile.gz', 'r');
while (!gzeof($gz)) {
  echo gzgetc($gz);
}
gzclose($gz);
?>

    
```

</div>

# See Also

`gzopen`, `gzgets`
