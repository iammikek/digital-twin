<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getName

Gets extension name

# Description

    string ReflectionExtension::getName()

Gets the extensions name.

# Parameters

# Return Values

The extensions name.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getName example

</div>

```
<?php
$ext = new ReflectionExtension('mysqli');
var_dump($ext->getName());
?>

    
```

    string(6) "mysqli"

        

</div>

# See Also

ReflectionExtension::getClassNames
