<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getclassnames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getClassNames

Gets class names

# Description

    array ReflectionExtension::getClassNames()

Gets a listing of class names as defined in the extension.

# Parameters

# Return Values

An `array` of class names, as defined in the extension. If no classes are defined, an empty array is returned.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getClassNames example

</div>

```
<?php
$ext = new ReflectionExtension('XMLWriter');
var_dump($ext->getClassNames());
?>

    
```

    array(1) {
      [0]=>
      string(9) "XMLWriter"
    }

        

</div>

# See Also

ReflectionExtension::getClasses, ReflectionExtension::getName
