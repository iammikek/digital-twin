<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getclasses.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getClasses

Gets classes

# Description

    array ReflectionExtension::getClasses()

Gets a list of classes from an extension.

# Parameters

# Return Values

An array of `ReflectionClass` objects, one for each class within the extension. If no classes are defined, an empty array is returned.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getClasses example

</div>

```
<?php
$ext = new ReflectionExtension('XMLWriter');
var_dump($ext->getClasses());
?>

    
```

    array(1) {
      ["XMLWriter"]=>
      object(ReflectionClass)#2 (1) {
        ["name"]=>
        string(9) "XMLWriter"
      }
    }

        

</div>

# See Also

ReflectionExtension::getClassNames
