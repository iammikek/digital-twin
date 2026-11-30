<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::getFlags

Gets flags for the SplFileObject

# Description

    int SplFileObject::getFlags()

Gets the flags set for an instance of SplFileObject as an `int`.

# Parameters

# Return Values

Returns an `int` representing the flags.

# Examples

<div class="example">

<div class="title">

SplFileObject::getFlags example

</div>

```
<?php
$file = new SplFileObject(__FILE__, "r");

if ($file->getFlags() & SplFileObject::SKIP_EMPTY) {
    echo "Skipping empty lines\n";
} else {
    echo "Not skipping empty lines\n";
}

$file->setFlags(SplFileObject::SKIP_EMPTY);

if ($file->getFlags() & SplFileObject::SKIP_EMPTY) {
    echo "Skipping empty lines\n";
} else {
    echo "Not skipping empty lines\n";
}
?>

    
```

    Not skipping empty lines
    Skipping empty lines


        

</div>

# See Also

SplFileObject::setFlags
