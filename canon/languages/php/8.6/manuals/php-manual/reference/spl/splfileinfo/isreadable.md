<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/isreadable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isReadable

Tells if file is readable

# Description

    bool SplFileInfo::isReadable()

Check if the file is readable.

# Parameters

# Return Values

Returns `true` if readable, `false` otherwise.

# Examples

<div class="example">

<div class="title">

SplFileInfo::isReadable example

</div>

```
<?php
$info = new SplFileInfo('readable.jpg');
if ($info->isReadable()) {
    echo $info->getFilename() . ' is readable';
}
?>

    
```

    readable.jpg is readable

        

</div>
