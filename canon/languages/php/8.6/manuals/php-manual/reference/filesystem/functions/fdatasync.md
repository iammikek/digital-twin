<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fdatasync.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdatasync

Synchronizes data (but not meta-data) to the file

# Description

    bool fdatasync(resource $stream)

This function synchronizes `stream` contents to storage media, just like `fsync` does, but it does not synchronize file meta-data. Note that this function is only effectively different in POSIX systems. In Windows, this function is aliased to `fsync`.

# Parameters

`stream`  

# Return Values

# Examples

<div class="example">

<div class="title">

`fdatasync` example

</div>

```
<?php

$file = 'test.txt';

$stream = fopen($file, 'w');
fwrite($stream, 'test data');
fwrite($stream, "\r\n");
fwrite($stream, 'additional data');

fdatasync($stream);
fclose($stream);
?>

    
```

</div>

# See Also

`fflush`, `fsync`
