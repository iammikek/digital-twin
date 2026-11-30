<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fgets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fgets

Gets line from file pointer

# Description

    string fgets(resource $stream, [int $length = null])

Gets a line from file pointer.

# Parameters

`stream`  

`length`  
Reading ends when `length` - 1 bytes have been read, or a newline (which is included in the return value), or an EOF (whichever comes first). If no length is specified, it will keep reading from the stream until it reaches the end of the line.

# Return Values

Returns a string of up to `length` - 1 bytes read from the file pointed to by `stream`. If there is no more data to read in the file pointer, then `false` is returned.

If an error occurs, `false` is returned.

# Errors/Exceptions

Throws a ValueError if `length` is less than `1`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `length` is less than `1`. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

Reading a file line by line

</div>

```
<?php

$fp = @fopen("/tmp/inputfile.txt", "r");

if ($fp) {
    while (($buffer = fgets($fp, 4096)) !== false) {
        echo $buffer, PHP_EOL;
    }

    if (!feof($fp)) {
        echo "Error: unexpected fgets() fail\n";
    }

    fclose($fp);
}

?>

    
```

</div>

# Notes

> [!NOTE]
> People used to the 'C' semantics of `fgets` should note the difference in how `EOF` is returned.

# See Also

`fgetss`, `fread`, `fgetc`, `stream_get_line`, `fopen`, `popen`, `fsockopen`, `stream_set_timeout`
