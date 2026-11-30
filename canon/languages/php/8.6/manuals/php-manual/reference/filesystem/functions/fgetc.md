<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fgetc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fgetc

Gets character from file pointer

# Description

    string fgetc(resource $stream)

Gets a character from the given file pointer.

# Parameters

`stream`  

# Return Values

Returns a string containing a single character read from the file pointed to by `stream`. Returns `false` on EOF.

# Examples

<div class="example">

<div class="title">

A `fgetc` example

</div>

```
<?php
$fp = fopen('somefile.txt', 'r');
if (!$fp) {
    echo 'Could not open file somefile.txt';
}
while (false !== ($char = fgetc($fp))) {
    echo "$char\n";
}
?>

    
```

</div>

# Notes

# See Also

`fread`, `fopen`, `popen`, `fsockopen`, `fgets`
