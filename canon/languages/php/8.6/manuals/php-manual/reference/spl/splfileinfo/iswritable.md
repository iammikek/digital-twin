<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/iswritable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isWritable

Tells if the entry is writable

# Description

    bool SplFileInfo::isWritable()

Checks if the current entry is writable.

# Parameters

# Return Values

Returns `true` if writable, `false` otherwise;

# Examples

<div class="example">

<div class="title">

SplFileInfo::isWritable example

</div>

```
<?php
$info = new SplFileInfo('locked.jpg');
if (!$info->isWritable()) {
    echo $info->getFilename() . ' is not writable';
}
?>

    
```

    locked.jpg is not writable

        

</div>
