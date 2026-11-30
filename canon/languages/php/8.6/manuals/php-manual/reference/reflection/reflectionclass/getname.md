<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getName

Gets class name

# Description

    string ReflectionClass::getName()

Gets the class name.

# Parameters

# Return Values

The class name.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getName example

</div>

```
<?php
namespace A\B;

class Foo { }

$function = new \ReflectionClass('stdClass');

var_dump($function->inNamespace());
var_dump($function->getName());
var_dump($function->getNamespaceName());
var_dump($function->getShortName());

$function = new \ReflectionClass('A\\B\\Foo');

var_dump($function->inNamespace());
var_dump($function->getName());
var_dump($function->getNamespaceName());
var_dump($function->getShortName());
?>

    
```

    bool(false)
    string(8) "stdClass"
    string(0) ""
    string(8) "stdClass"

    bool(true)
    string(7) "A\B\Foo"
    string(3) "A\B"
    string(3) "Foo"

        

</div>

# See Also

ReflectionClass::getNamespaceName
