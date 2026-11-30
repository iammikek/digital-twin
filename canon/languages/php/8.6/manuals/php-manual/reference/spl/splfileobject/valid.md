<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::valid

Not at EOF

# Description

    bool SplFileObject::valid()

Check whether EOF has been reached.

# Parameters

# Return Values

Returns `true` if not reached EOF, `false` otherwise.

# Examples

<div class="example">

<div class="title">

SplFileObject::valid example

</div>

```
<?php
// Loop over a file, line by line
$file = new SplFileObject("file.txt");
while ($file->valid()) {
    echo $file->fgets();
}
?>

    
```

</div>

# See Also

SplFileObject::current, SplFileObject::key, SplFileObject::seek, SplFileObject::next, SplFileObject::rewind
