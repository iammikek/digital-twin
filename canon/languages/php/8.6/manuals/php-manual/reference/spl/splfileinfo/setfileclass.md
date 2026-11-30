<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/setfileclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::setFileClass

Sets the class used with

SplFileInfo::openFile

# Description

    void SplFileInfo::setFileClass([string $class = SplFileObject::class])

Use this method to set a custom class which will be used when SplFileInfo::openFile is called. The class name passed to this method must be `SplFileObject` or a class derived from `SplFileObject`.

# Parameters

`class`  
The class name to use when SplFileInfo::openFile is called.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplFileInfo::setFileClass` example

</div>

```
<?php
// Create a class extending SplFileObject
class MyFoo extends SplFileObject {}

$info = new SplFileInfo(__FILE__);
// Set the class to use
$info->setFileClass('MyFoo');
var_dump($info->openFile());
?>

    
```

    object(MyFoo)#2 (0) { } 

        

</div>

# See Also

SplFileInfo::openFile
