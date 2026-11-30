<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/fflush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::fflush

Flushes the output to the file

# Description

    bool SplFileObject::fflush()

Forces a write of all buffered output to the file.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

SplFileObject::fflush example

</div>

```
<?php
$file = new SplFileObject('misc.txt', 'r+');
$file->rewind();
$file->fwrite("Foo");
$file->fflush();
$file->ftruncate($file->ftell());
?>

    
```

</div>

# See Also

SplFileObject::fwrite
