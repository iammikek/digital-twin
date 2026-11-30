<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::setFlags

Sets flags for the SplFileObject

# Description

    void SplFileObject::setFlags(int $flags)

Sets the flags to be used by the `SplFileObject`.

# Parameters

`flags`  
Bit mask of the flags to set. See [SplFileObject constants](#splfileobject.constants) for the available flags.

# Return Values

# Examples

<div class="example">

<div class="title">

SplFileObject::setFlags example

</div>

```
<?php
$file = new SplFileObject("data.csv");
$file->setFlags(SplFileObject::READ_CSV);
foreach ($file as $fields) {
    var_dump($fields);
}
?>

    
```

</div>

# See Also

SplFileObject::getFlags
