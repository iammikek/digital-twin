<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/ftell.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftell

Returns the current position of the file read/write pointer

# Description

    int ftell(resource $stream)

Returns the position of the file pointer referenced by `stream`.

# Parameters

`stream`  
The file pointer must be valid, and must point to a file successfully opened by `fopen` or `popen`. `ftell` gives undefined results for append-only streams (opened with "a" flag).

# Return Values

Returns the position of the file pointer referenced by `stream` as an integer; i.e., its offset into the file stream.

If an error occurs, returns `false`.

# Examples

<div class="example">

<div class="title">

`ftell` example

</div>

```
<?php

// opens a file and read some data
$fp = fopen("/etc/passwd", "r");
$data = fgets($fp, 12);

// where are we ?
echo ftell($fp); // 11

fclose($fp);

?>

    
```

</div>

# See Also

`fopen`, `popen`, `fseek`, `rewind`
