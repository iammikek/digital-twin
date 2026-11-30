<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fread

Read from file

# Description

    string SplFileObject::fread(int $length)

Reads the given number of bytes from the file.

# Parameters

`length`  
The number of bytes to read.

# Return Values

Returns the string read from the file .

# Examples

<div id="splfileobject.fread.examples.basic" class="example">

<div class="title">

SplFileObject::fread example

</div>

```
<?php
// Get contents of a file into a string
$filename = "/usr/local/something.txt";
$file = new SplFileObject($filename, "r");
$contents = $file->fread($file->getSize());
?>

    
```

</div>

# Notes

> [!NOTE]
> Note that SplFileObject::fread reads from the current position of the file pointer. Use SplFileObject::ftell to find the current position of the pointer and SplFileObject::rewind (or SplFileObject::fseek) to rewind the pointer position.

# See Also

`fread`
