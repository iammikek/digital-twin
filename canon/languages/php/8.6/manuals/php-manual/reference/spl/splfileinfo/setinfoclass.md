<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/setinfoclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::setInfoClass

Sets the class used with

SplFileInfo::getFileInfo

and

SplFileInfo::getPathInfo

# Description

    void SplFileInfo::setInfoClass([string $class = SplFileInfo::class])

Use this method to set a custom class which will be used when SplFileInfo::getFileInfo and SplFileInfo::getPathInfo are called. The class name passed to this method must be `SplFileInfo` or a class derived from `SplFileInfo`.

# Parameters

`class`  
The class name to use when SplFileInfo::getFileInfo and SplFileInfo::getPathInfo are called.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplFileInfo::setFileClass` example

</div>

```
<?php
// Define a class which extends SplFileInfo
class MyFoo extends SplFileInfo {}

$info = new SplFileInfo('foo');
// Set the class name to use
$info->setInfoClass('MyFoo');
var_dump($info->getFileInfo());
?>

    
```

    object(MyFoo)#2 (0) { } 

        

</div>

# See Also

SplFileInfo::getFileInfo
