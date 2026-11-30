<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getmethods.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getMethods

Gets an array of methods

# Description

    array ReflectionClass::getMethods([int $filter = null])

Gets an array of methods for the class.

# Parameters

`filter`  
Filter the results to include only methods with certain attributes. Defaults to no filtering.

Any bitwise disjunction of `ReflectionMethod::IS_STATIC`, `ReflectionMethod::IS_PUBLIC`, `ReflectionMethod::IS_PROTECTED`, `ReflectionMethod::IS_PRIVATE`, `ReflectionMethod::IS_ABSTRACT`, `ReflectionMethod::IS_FINAL`, so that all methods with *any* of the given attributes will be returned.

> [!NOTE]
> Note that other bitwise operations, for instance `~` will not work as expected. In other words, it is not possible to retrieve all non-static methods, for example.

# Return Values

An `array` of `ReflectionMethod` objects reflecting each method.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 7.2.0   | `filter` is nullable now. |

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::getMethods

</div>

```
<?php
class Apple {
    public function firstMethod() { }
    final protected function secondMethod() { }
    private static function thirdMethod() { }
}

$class = new ReflectionClass('Apple');
$methods = $class->getMethods();
var_dump($methods);
?>

    
```

    array(3) {
      [0]=>
      object(ReflectionMethod)#2 (2) {
        ["name"]=>
        string(11) "firstMethod"
        ["class"]=>
        string(5) "Apple"
      }
      [1]=>
      object(ReflectionMethod)#3 (2) {
        ["name"]=>
        string(12) "secondMethod"
        ["class"]=>
        string(5) "Apple"
      }
      [2]=>
      object(ReflectionMethod)#4 (2) {
        ["name"]=>
        string(11) "thirdMethod"
        ["class"]=>
        string(5) "Apple"
      }
    }

        

</div>

<div class="example">

<div class="title">

Filtering results from ReflectionClass::getMethods

</div>

```
<?php
class Apple {
    public function firstMethod() { }
    final protected function secondMethod() { }
    private static function thirdMethod() { }
}

$class = new ReflectionClass('Apple');
$methods = $class->getMethods(ReflectionMethod::IS_STATIC | ReflectionMethod::IS_FINAL);
var_dump($methods);
?>

    
```

    array(2) {
      [0]=>
      object(ReflectionMethod)#2 (2) {
        ["name"]=>
        string(12) "secondMethod"
        ["class"]=>
        string(5) "Apple"
      }
      [1]=>
      object(ReflectionMethod)#3 (2) {
        ["name"]=>
        string(11) "thirdMethod"
        ["class"]=>
        string(5) "Apple"
      }
    }

        

</div>

# See Also

ReflectionClass::getMethod, `get_class_methods`
