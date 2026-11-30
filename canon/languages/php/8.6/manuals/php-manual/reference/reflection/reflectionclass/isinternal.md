<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/isinternal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isInternal

Checks if class is defined internally by an extension, or the core

# Description

    bool ReflectionClass::isInternal()

Checks if the class is defined internally by an extension, or the core, as opposed to user-defined.

# Parameters

# Return Values

Returns `true` if the class is defined internally by an extension or core, or `false` otherwise.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::isInternal

</div>

```
<?php
$internalclass = new ReflectionClass('ReflectionClass');

class Apple {}
$userclass = new ReflectionClass('Apple');

var_dump($internalclass->isInternal());
var_dump($userclass->isInternal());
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionClass::isUserDefined
