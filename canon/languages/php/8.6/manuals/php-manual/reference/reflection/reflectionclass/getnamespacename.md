<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getnamespacename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getNamespaceName

Gets namespace name

# Description

    string ReflectionClass::getNamespaceName()

Gets the namespace name.

# Parameters

# Return Values

The namespace name.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getNamespaceName example

</div>

```
<?php
namespace A\B;

class Foo { }

$class = new \ReflectionClass('stdClass');

var_dump($class->inNamespace());
var_dump($class->getName());
var_dump($class->getNamespaceName());
var_dump($class->getShortName());

$class = new \ReflectionClass('A\\B\\Foo');

var_dump($class->inNamespace());
var_dump($class->getName());
var_dump($class->getNamespaceName());
var_dump($class->getShortName());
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

ReflectionClass::getParentClass, [namespaces](#language.namespaces)
