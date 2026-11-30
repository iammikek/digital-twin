<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fwrite.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fwrite

Write to file

# Description

    int SplFileObject::fwrite(string $data, [int $length = null])

Writes the contents of `data` to the file

# Parameters

`data`  
The string to be written to the file.

`length`  
If the `length` argument is `int`, writing will stop after `length` bytes have been written or the end of `data` is reached, whichever comes first.

# Return Values

Returns the number of bytes written, or `false` on error.

# Changelog

| Version | Description                                                  |
|---------|--------------------------------------------------------------|
| 8.5.0   | `length` is now nullable.                                    |
| 7.4.0   | The function now returns `false` instead of zero on failure. |

# Examples

<div class="example">

<div class="title">

SplFileObject::fwrite example

</div>

```
<?php
$file = new SplFileObject("fwrite.txt", "w");
$written = $file->fwrite("12345");
echo "Wrote $written bytes to file";
?>

    
```

    Wrote 5 bytes to file

        

</div>

# See Also

`fwrite`
