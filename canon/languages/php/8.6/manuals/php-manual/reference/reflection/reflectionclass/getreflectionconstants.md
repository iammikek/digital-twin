<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getreflectionconstants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getReflectionConstants

Gets class constants

# Description

    array ReflectionClass::getReflectionConstants([int $filter = null])

Retrieves reflected constants.

# Parameters

`filter`  
The optional filter, for filtering desired constant visibilities. It's configured using the [ReflectionClassConstant constants](#reflectionclassconstant.constants.modifiers), and defaults to all constant visibilities.

# Return Values

An array of `ReflectionClassConstant` objects.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `filter` has been added. |

# Examples

<div id="reflectionclass.getreflectionconstants.example" class="example">

<div class="title">

Basic `ReflectionClass::getReflectionConstants` example

</div>

```
<?php
class Foo {
    public    const FOO  = 1;
    protected const BAR  = 2;
    private   const BAZ  = 3;
}

$foo = new Foo();

$reflect = new ReflectionClass($foo);
$consts  = $reflect->getReflectionConstants();

foreach ($consts as $const) {
    print $const->getName() . "\n";
}

var_dump($consts);

?>

   
```

    FOO
    BAR
    BAZ
    array(3) {
      [0]=>
      object(ReflectionClassConstant)#3 (2) {
        ["name"]=>
        string(3) "FOO"
        ["class"]=>
        string(3) "Foo"
      }
      [1]=>
      object(ReflectionClassConstant)#4 (2) {
        ["name"]=>
        string(3) "BAR"
        ["class"]=>
        string(3) "Foo"
      }
      [2]=>
      object(ReflectionClassConstant)#5 (2) {
        ["name"]=>
        string(3) "BAZ"
        ["class"]=>
        string(3) "Foo"
      }
    }

       

</div>

# See Also

ReflectionClass::getReflectionConstant, `ReflectionClassConstant`
