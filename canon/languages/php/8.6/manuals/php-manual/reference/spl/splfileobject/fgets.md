<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fgets.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fgets

Gets line from file

# Description

    string SplFileObject::fgets()

Gets a line from the file.

# Parameters

# Return Values

Returns a string containing the next line from the file.

# Errors/Exceptions

Throws a `RuntimeException` if the file cannot be read.

# Examples

<div class="example">

<div class="title">

SplFileObject::fgets example

</div>

This example simply outputs the contents of `file.txt` line-by-line.

```
<?php
$file = new SplFileObject("file.txt");
while (!$file->eof()) {
    echo $file->fgets();
}
?>

    
```

</div>

# See Also

`fgets`, SplFileObject::fgetss, SplFileObject::fgetc, SplFileObject::current
