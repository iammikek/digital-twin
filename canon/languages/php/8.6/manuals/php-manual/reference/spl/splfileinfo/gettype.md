<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getType

Gets file type

# Description

    string SplFileInfo::getType()

Returns the type of the file referenced.

# Parameters

# Return Values

A `string` representing the type of the entry. May be one of `file`, `link`, `dir`, `block`, `fifo`, `char`, `socket`, or `unknown`, or `false` on failure.

# Errors/Exceptions

Throws a `RuntimeException` on error.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getType` example

</div>

```
<?php

$info = new SplFileInfo(__FILE__);
echo $info->getType().PHP_EOL;

$info = new SplFileInfo(dirname(__FILE__));
echo $info->getType();

?>

    
```

    file
    dir

        

</div>
