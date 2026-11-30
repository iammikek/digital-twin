<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/hasproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::hasProperty

Checks if property is defined

# Description

    bool ReflectionClass::hasProperty(string $name)

Checks whether the specified property is defined.

# Parameters

`name`  
Name of the property being checked for.

# Return Values

`true` if it has the property, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionClass::hasProperty example

</div>

```
<?php
class Foo {
    public    $p1;
    protected $p2;
    private   $p3;

}

$obj = new ReflectionObject(new Foo());

var_dump($obj->hasProperty("p1"));
var_dump($obj->hasProperty("p2"));
var_dump($obj->hasProperty("p3"));
var_dump($obj->hasProperty("p4"));
?>

    
```

    bool(true)
    bool(true)
    bool(true)
    bool(false)

        

</div>

# See Also

ReflectionClass::hasConstant, ReflectionClass::hasMethod
