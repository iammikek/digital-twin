<!-- Source: PHP Documentation, php/doc-en, reference/classobj/functions/property-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

property_exists

Checks if the object or class has a property

# Description

    bool property_exists(object $object_or_class, string $property)

This function checks if the given `property` exists in the specified class.

> [!NOTE]
> As opposed to `isset`, `property_exists` returns `true` even if the property has the value `null`.

# Parameters

`object_or_class`  
The class name or an object of the class to test for

`property`  
The name of the property

# Return Values

Returns `true` if the property exists, `false` if it doesn't exist.

# Examples

<div class="example">

<div class="title">

A `property_exists` example

</div>

```
<?php

class myClass {
    public $mine;
    private $xpto;
    static protected $test;

    static function test() {
        var_dump(property_exists('myClass', 'xpto')); //true
    }
}

var_dump(property_exists('myClass', 'mine'));   //true
var_dump(property_exists(new myClass, 'mine')); //true
var_dump(property_exists('myClass', 'xpto'));   //true
var_dump(property_exists('myClass', 'bar'));    //false
var_dump(property_exists('myClass', 'test'));   //true
myClass::test();

?>

    
```

</div>

`property_exists` returns `true` regardless of property visibility, detects dynamic properties added to instances (when the class uses `#[AllowDynamicProperties]`), and ignores [`__isset`](#language.oop5.overloading.members) and `__get` magic methods.

<div class="example">

<div class="title">

Visibility, dynamic properties, and magic methods

</div>

```
<?php

#[AllowDynamicProperties]
class MyClass {
    public $public;
    private $private;
    static protected $protectedStatic;

    // ignored by property_exists
    public function __isset(string $name): bool {
        return true;
    }

    // ignored by property_exists
    public function __get(string $name): string {
        return '';
    }
}

$instance = new MyClass();
$instance->instanced = 'abc';

var_dump(property_exists($instance, 'public'));          // true  (public)
var_dump(property_exists($instance, 'private'));         // true  (visibility ignored)
var_dump(property_exists($instance, 'protectedStatic')); // true  (visibility ignored)
var_dump(property_exists($instance, 'instanced'));       // true  (dynamic property on instance)
var_dump(property_exists($instance, 'undefined'));       // false (not declared, __isset ignored)

var_dump(property_exists(MyClass::class, 'public'));    // true
var_dump(property_exists(MyClass::class, 'instanced')); // false (dynamic props not on class)
var_dump(property_exists(MyClass::class, 'undefined')); // false

?>

    
```

    bool(true)
    bool(true)
    bool(true)
    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(false)

        

</div>

# Notes

> [!NOTE]
> The `property_exists` function cannot detect properties that are magically accessible using the [`__get`](#language.oop5.overloading.members) magic method.

# See Also

`method_exists`
