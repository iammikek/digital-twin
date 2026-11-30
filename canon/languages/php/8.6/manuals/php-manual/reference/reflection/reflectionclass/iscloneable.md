<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/iscloneable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::isCloneable

Returns whether this class is cloneable

# Description

    bool ReflectionClass::isCloneable()

Returns whether this class is cloneable.

# Parameters

# Return Values

Returns `true` if the class is cloneable, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::isCloneable

</div>

```
<?php
class NotCloneable {
    public $var1;
    
    private function __clone() {
    }
}

class Cloneable {
    public $var1;
}

$notCloneable = new ReflectionClass('NotCloneable');
$cloneable = new ReflectionClass('Cloneable');

var_dump($notCloneable->isCloneable());
var_dump($cloneable->isCloneable());
?>

    
```

    bool(false)
    bool(true)

        

</div>
