<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/createfrommethodname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::createFromMethodName

Creates a new ReflectionMethod

# Description

    static ReflectionMethod::createFromMethodName(string $method)

Creates a new `ReflectionMethod`.

# Parameters

`method`  
Class name and method name delimited by `::`.

# Return Values

Returns a new `ReflectionMethod` on success.

# Errors/Exceptions

A `ReflectionException` is thrown if the given method does not exist.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::createFromMethodName example

</div>

```
<?php

class Foo {
    public function bar() {

    }
}

$methodInfo = ReflectionMethod::createFromMethodName("Foo::bar");
var_dump($methodInfo);
?>

    
```

    object(ReflectionMethod)#1 (2) {
      ["name"]=>
      string(3) "bar"
      ["class"]=>
      string(3) "Foo"
    }

        

</div>
