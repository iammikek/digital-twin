<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/fread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fread

Binary-safe file read

# Description

    string fread(resource $stream, int $length)

`fread` reads up to `length` bytes from the file pointer referenced by `stream`. Reading stops as soon as one of the following conditions is met:

- `length` bytes have been read

- EOF (end of file) is reached

- a packet becomes available or the [ socket timeout](#function.socket-set-timeout) occurs (for network streams)

- if the stream is read buffered and it does not represent a plain file, at most one read of up to a number of bytes equal to the chunk size (usually 8192) is made; depending on the previously buffered data, the size of the returned data may be larger than the chunk size.

# Parameters

`stream`  

`length`  
Up to `length` number of bytes read.

# Return Values

Returns the read string .

# Examples

<div class="example">

<div class="title">

A simple `fread` example

</div>

```
<?php
// get contents of a file into a string
$filename = "/usr/local/something.txt";
$handle = fopen($filename, "r");
$contents = fread($handle, filesize($filename));
fclose($handle);
?>

    
```

</div>

<div class="example">

<div class="title">

Binary `fread` example

</div>

> [!WARNING]
> On systems which differentiate between binary and text files (i.e. Windows) the file must be opened with 'b' included in `fopen` mode parameter.

```
<?php
$filename = "c:\\files\\somepic.gif";
$handle = fopen($filename, "rb");
$contents = fread($handle, filesize($filename));
fclose($handle);
?>

    
```

</div>

<div class="example">

<div class="title">

Remote `fread` examples

</div>

> [!WARNING]
> When reading from anything that is not a regular local file, such as streams returned when reading [remote files](#features.remote-files) or from `popen` and `fsockopen`, reading will stop after a packet is available. This means that you should collect the data together in chunks as shown in the examples below.

```
<?php
$handle = fopen("http://www.example.com/", "rb");
$contents = stream_get_contents($handle);
fclose($handle);
?>

    
```

```
<?php
$handle = fopen("http://www.example.com/", "rb");
if (FALSE === $handle) {
    exit("Failed to open stream to URL");
}

$contents = '';

while (!feof($handle)) {
    $contents .= fread($handle, 8192);
}
fclose($handle);
?>

    
```

</div>

# Notes

> [!NOTE]
> If you just want to get the contents of a file into a string, use `file_get_contents` as it has much better performance than the code above.

> [!NOTE]
> Note that `fread` reads from the current position of the file pointer. Use `ftell` to find the current position of the pointer and `rewind` to rewind the pointer position.

# See Also

`fwrite`, `fopen`, `fsockopen`, `popen`, `fgets`, `fgetss`, `fscanf`, `file`, `fpassthru`, `fseek`, `ftell`, `rewind`, `unpack`
