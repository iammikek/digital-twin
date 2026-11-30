<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getextensionname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getExtensionName

Gets the name of the extension which defined the class

# Description

    string ReflectionClass::getExtensionName()

Gets the name of the extension which defined the class.

# Parameters

# Return Values

The name of the extension which defined the class, or `false` for user-defined classes.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getExtensionName

</div>

```
<?php
$class = new ReflectionClass('ReflectionClass');
$extension = $class->getExtensionName();
var_dump($extension);
?>

    
```

    string(10) "Reflection"

        

</div>

# See Also

ReflectionClass::getExtension
