<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fgetc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fgetc

Gets character from file

# Description

    string SplFileObject::fgetc()

Gets a character from the file.

# Parameters

# Return Values

Returns a string containing a single character read from the file or `false` on EOF.

# Examples

<div class="example">

<div class="title">

SplFileObject::fgetc example

</div>

```
<?php
$file = new SplFileObject('file.txt');
while (false !== ($char = $file->fgetc())) {
    echo "$char\n";
}
?>

    
```

</div>

# See Also

SplFileObject::fgets
