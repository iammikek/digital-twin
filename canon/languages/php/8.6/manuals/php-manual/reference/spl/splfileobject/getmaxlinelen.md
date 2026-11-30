<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/getmaxlinelen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::getMaxLineLen

Get maximum line length

# Description

    int SplFileObject::getMaxLineLen()

Gets the maximum line length as set by SplFileObject::setMaxLineLen.

# Parameters

# Return Values

Returns the maximum line length if one has been set with SplFileObject::setMaxLineLen, default is `0`.

# Examples

<div class="example">

<div class="title">

SplFileObject::getMaxLineLen example

</div>

```
<?php
$file = new SplFileObject("file.txt");
var_dump($file->getMaxLineLen());

$file->setMaxLineLen(20);
var_dump($file->getMaxLineLen());
?>

    
```

    int(0)
    int(20)

        

</div>

# See Also

SplFileObject::setMaxLineLen
