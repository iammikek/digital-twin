<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getExtension

Gets a

ReflectionExtension

object for the extension which defined the class

# Description

    ReflectionExtension ReflectionClass::getExtension()

Gets a `ReflectionExtension` object for the extension which defined the class.

# Parameters

# Return Values

A `ReflectionExtension` object representing the extension which defined the class, or `null` for user-defined classes.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getExtension

</div>

```
<?php
$class = new ReflectionClass('ReflectionClass');
$extension = $class->getExtension();
var_dump($extension);
?>

    
```

    object(ReflectionExtension)#2 (1) {
      ["name"]=>
      string(10) "Reflection"
    }

        

</div>

# See Also

ReflectionClass::getExtensionName
