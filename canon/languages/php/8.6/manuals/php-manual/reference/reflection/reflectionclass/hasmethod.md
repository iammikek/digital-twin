<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/hasmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::hasMethod

Checks if method is defined

# Description

    bool ReflectionClass::hasMethod(string $name)

Checks whether a specific method is defined in a class.

# Parameters

`name`  
Name of the method being checked for.

# Return Values

`true` if it has the method, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionClass::hasMethod example

</div>

```
<?php
Class C {
    public function publicFoo() {
        return true;
    }

    protected function protectedFoo() {
        return true;
    }

    private function privateFoo() {
        return true;
    }

    static function staticFoo() {
        return true;
    }
}

$rc = new ReflectionClass("C");

var_dump($rc->hasMethod('publicFoo'));

var_dump($rc->hasMethod('protectedFoo'));

var_dump($rc->hasMethod('privateFoo'));

var_dump($rc->hasMethod('staticFoo'));

// C should not have method bar
var_dump($rc->hasMethod('bar'));

// Method names are case insensitive
var_dump($rc->hasMethod('PUBLICfOO'));
?>

    
```

    bool(true)
    bool(true)
    bool(true)
    bool(true)
    bool(false)
    bool(true)

        

</div>

# See Also

ReflectionClass::hasConstant, ReflectionClass::hasProperty
