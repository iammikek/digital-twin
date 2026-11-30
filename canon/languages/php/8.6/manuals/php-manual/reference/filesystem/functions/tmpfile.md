<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/tmpfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tmpfile

Creates a temporary file

# Description

    resource tmpfile()

Creates a temporary file with a unique name in read-write-binary (w+b) mode and returns a file handle.

The file is automatically removed when closed (for example, by calling `fclose`, or when there are no remaining references to the file handle returned by `tmpfile`), or when the script ends.

> [!CAUTION]
> If the script terminates unexpectedly, the temporary file may not be deleted.

# Parameters

# Return Values

Returns a file handle, similar to the one returned by `fopen`, for the new file.

# Examples

<div class="example">

<div class="title">

`tmpfile` example

</div>

```
<?php
$temp = tmpfile();
fwrite($temp, "writing to tempfile");
fseek($temp, 0);
echo fread($temp, 1024);
fclose($temp); // this removes the file
?>

    
```

    writing to tempfile

        

</div>

# See Also

`tempnam`, `sys_get_temp_dir`
