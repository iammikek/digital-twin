<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/ftruncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::ftruncate

Truncates the file to a given length

# Description

    bool SplFileObject::ftruncate(int $size)

Truncates the file to `size` bytes.

# Parameters

`size`  
The size to truncate to.

> [!NOTE]
> If `size` is larger than the file it is extended with null bytes.
>
> If `size` is smaller than the file, the extra data will be lost.

# Return Values

# Examples

<div class="example">

<div class="title">

SplFileObject::ftruncate example

</div>

```
<?php
// Create file containing "Hello World!"
$file = new SplFileObject("/tmp/ftruncate", "w+");
$file->fwrite("Hello World!");

// Truncate to 5 bytes
$file->ftruncate(5);

// Rewind and read data
$file->rewind();
echo $file->fgets();
?>

    
```

    Hello

        

</div>

# See Also

`ftruncate`
