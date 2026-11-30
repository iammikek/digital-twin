<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fflush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fflush

Flushes the output to a file

# Description

    bool fflush(resource $stream)

This function forces a write of all buffered output to the resource pointed to by the file `stream`.

# Parameters

`stream`  

# Return Values

# Examples

<div class="example">

<div class="title">

File write example using `fflush`

</div>

```
<?php
$filename = 'bar.txt';

$file = fopen($filename, 'r+');
rewind($file);
fwrite($file, 'Foo');
fflush($file);
ftruncate($file, ftell($file));
fclose($file);
?>

    
```

</div>

# See Also

`clearstatcache`, `fwrite`
