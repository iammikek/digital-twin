<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/ftruncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftruncate

Truncates a file to a given length

# Description

    bool ftruncate(resource $stream, int $size)

Takes the filepointer, `stream`, and truncates the file to length, `size`.

# Parameters

`stream`  
The file pointer.

> [!NOTE]
> The `stream` must be open for writing.

`size`  
The size to truncate to.

> [!NOTE]
> If `size` is larger than the file then the file is extended with null bytes.
>
> If `size` is smaller than the file then the file is truncated to that size.

# Return Values

# Examples

<div class="example">

<div class="title">

File truncation example

</div>

```
<?php
$filename = 'lorem_ipsum.txt';

$handle = fopen($filename, 'r+');
ftruncate($handle, rand(1, filesize($filename)));
rewind($handle);
echo fread($handle, filesize($filename));
fclose($handle);
?>

    
```

</div>

# Notes

> [!NOTE]
> The file pointer is *not* changed.

# See Also

`fopen`, `fseek`
