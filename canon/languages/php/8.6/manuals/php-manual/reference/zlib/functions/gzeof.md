<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzeof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzeof

Test for

EOF

on a gz-file pointer

# Description

    bool gzeof(resource $stream)

Tests the given GZ file pointer for EOF.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

Returns `true` if the gz-file pointer is at EOF or an error occurs; otherwise returns `false`.

# Examples

<div class="example">

<div class="title">

`gzeof` example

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
