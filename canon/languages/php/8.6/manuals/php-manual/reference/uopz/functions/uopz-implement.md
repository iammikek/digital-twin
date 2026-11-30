<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-implement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_implement

Implements an interface at runtime

# Description

    bool uopz_implement(string $class, string $interface)

Makes `class` implement `interface`

# Parameters

`class`  

`interface`  

# Return Values

# Errors/Exceptions

As of PHP 7.4.0, `uopz_implement` throws a `RuntimeException`, if [OPcache](#book.opcache) is enabled, and the class entry of `class` is immutable.

# Examples

<div class="example">

<div class="title">

`uopz_implement` example

</div>

```
<?php
interface myInterface {}

class myClass {}

uopz_implement(myClass::class, myInterface::class);

var_dump(class_implements(myClass::class));
?>

   
```

    array(1) {
      ["myInterface"]=>
      string(11) "myInterface"
    }

       

</div>
