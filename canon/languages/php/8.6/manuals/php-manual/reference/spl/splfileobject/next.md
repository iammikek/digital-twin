<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::next

Read next line

# Description

    void SplFileObject::next()

Moves ahead to the next line in the file.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

SplFileObject::next example

</div>

```
<?php
// Read through file line by line
$file = new SplFileObject("misc.txt");
while (!$file->eof()) {
    echo $file->current();
    $file->next();
}
?>

    
```

</div>

# See Also

SplFileObject::current, SplFileObject::key, SplFileObject::seek, SplFileObject::rewind, SplFileObject::valid
