<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/eof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::eof

Reached end of file

# Description

    bool SplFileObject::eof()

Determine whether the end of file has been reached

# Parameters

# Return Values

Returns `true` if file is at EOF, `false` otherwise.

# Examples

<div class="example">

<div class="title">

SplFileObject::eof example

</div>

```
<?php
$file = new SplFileObject("fruits.txt");
while ( ! $file->eof()) {
    echo $file->fgets();
}
?>

    
```

    apple
    banana
    cherry
    date
    elderberry

        

</div>

# See Also

SplFileObject::valid, `feof`
