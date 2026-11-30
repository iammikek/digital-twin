<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzpassthru.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzpassthru

Output all remaining data on a gz-file pointer

# Description

    int gzpassthru(resource $stream)

Reads to EOF on the given gz-file pointer from the current position and writes the (uncompressed) results to standard output.

> [!NOTE]
> You may need to call `gzrewind` to reset the file pointer to the beginning of the file if you have already written data to it.

> [!TIP]
> If you just want to dump the contents of a file to the output buffer, without first modifying it or seeking to a particular offset, you may want to use the `readgzfile` function, which saves you the `gzopen` call.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

The number of uncompressed characters read from `stream` and passed through to the output, or `-1` if `stream` cannot be read, for instance because it was opened for writing.

# Examples

<div class="example">

<div class="title">

`gzpassthru` example

</div>

```
<?php
$fp = gzopen('file.gz', 'r');
gzpassthru($fp);
gzclose($fp);
?>

    
```

</div>
