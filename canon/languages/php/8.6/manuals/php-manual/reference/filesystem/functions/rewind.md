<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rewind

Rewind the position of a file pointer

# Description

    bool rewind(resource $stream)

Sets the file position indicator for `stream` to the beginning of the file stream.

> [!NOTE]
> If you have opened the file in append ("a" or "a+") mode, any data you write to the file will always be appended, regardless of the file pointer position.

# Parameters

`stream`  
The file pointer must be valid, and must point to a file successfully opened by `fopen`.

# Return Values

# Examples

<div class="example">

<div class="title">

`rewind` overwriting example

</div>

```
<?php
$handle = fopen('output.txt', 'r+');

fwrite($handle, 'Really long sentence.');
rewind($handle);
fwrite($handle, 'Foo');
rewind($handle);

echo fread($handle, filesize('output.txt'));

fclose($handle);
?>

    
```

    Foolly long sentence.

        

</div>

# See Also

`fread`, `fseek`, `ftell`, `fwrite`
