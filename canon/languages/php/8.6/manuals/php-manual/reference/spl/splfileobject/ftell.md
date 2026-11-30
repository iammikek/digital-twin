<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/ftell.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::ftell

Return current file position

# Description

    int SplFileObject::ftell()

Returns the position of the file pointer which represents the current offset in the file stream.

# Parameters

# Return Values

Returns the position of the file pointer as an integer, or `false` on error.

# Examples

<div class="example">

<div class="title">

SplFileObject::ftell example

</div>

```
<?php
$file = new SplFileObject("/etc/passwd");

// Read first line
$data = $file->fgets();

// Where are we?
echo $file->ftell();
?>

    
```

</div>

# See Also

`ftell`
