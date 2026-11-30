<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/innamespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::inNamespace

Checks if in namespace

# Description

    bool ReflectionClass::inNamespace()

Checks if this class is defined in a namespace.

# Parameters

# Return Values

Returns `true` if the class is in specified namespace or `false` otherwise.

# Examples

<div class="example">

<div class="title">

ReflectionClass::inNamespace example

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

ReflectionClass::getNamespaceName, [PHP Namespaces](#language.namespaces)
