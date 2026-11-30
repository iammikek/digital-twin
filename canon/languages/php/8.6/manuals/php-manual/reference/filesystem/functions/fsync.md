<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fsync.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fsync

Synchronizes changes to the file (including meta-data)

# Description

    bool fsync(resource $stream)

This function synchronizes changes to the file, including its meta-data. This is similar to `fflush`, but it also instructs the operating system to write to the storage media.

# Parameters

`stream`  

# Return Values

# Examples

<div class="example">

<div class="title">

`fsync` example

</div>

```
<?php

$file = 'test.txt';

$stream = fopen($file, 'w');
fwrite($stream, 'test data');
fwrite($stream, "\r\n");
fwrite($stream, 'additional data');

fsync($stream);
fclose($stream);
?>

    
```

</div>

# See Also

`fdatasync`, `fflush`
