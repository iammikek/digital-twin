<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::rewind

Rewind the file to the first line

# Description

    void SplFileObject::rewind()

Rewinds the file back to the first line.

# Parameters

# Return Values

# Errors/Exceptions

Throws a `RuntimeException` if cannot be rewound.

# Examples

<div class="example">

<div class="title">

SplFileObject::rewind example

</div>

```
<?php
$file = new SplFileObject("misc.txt");

// Loop over whole file
foreach ($file as $line) { }

// Rewind to first line
$file->rewind();

// Output first line
echo $file->current();
?>

    
```

</div>

# See Also

SplFileObject::current, SplFileObject::key, SplFileObject::seek, SplFileObject::next, SplFileObject::valid
