<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::seek

Seek to specified line

# Description

    void SplFileObject::seek(int $line)

Seek to specified line in the file.

# Parameters

`line`  
The zero-based line number to seek to.

# Return Values

# Errors/Exceptions

Throws a `LogicException` if the `line` is negative.

# Examples

<div class="example">

<div class="title">

SplFileObject::seek example

</div>

This example outputs the third line of the script which is found at position 2.

```
<?php
$file = new SplFileObject(__FILE__);
$file->seek(2);
echo $file->current();
?>

    
```

    $file->seek(2);


        

</div>

# See Also

SplFileObject::current, SplFileObject::key, SplFileObject::next, SplFileObject::rewind, SplFileObject::valid
