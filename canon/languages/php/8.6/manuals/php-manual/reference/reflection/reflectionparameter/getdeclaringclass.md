<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/getdeclaringclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::getDeclaringClass

Gets declaring class

# Description

    ReflectionClass ReflectionParameter::getDeclaringClass()

Gets the declaring class.

# Parameters

# Return Values

A `ReflectionClass` object or `null` if called on function.

# Examples

<div class="example">

<div class="title">

Getting the class that declared the method

</div>

```
<?php
class Foo
{
    public function bar(\DateTime $datetime)
    {
    }
}

class Baz extends Foo
{
}

$param = new \ReflectionParameter(['Baz', 'bar'], 0); 

var_dump($param->getDeclaringClass());

    
```

    object(ReflectionClass)#2 (1) {
      ["name"]=>
      string(3) "Foo"
    }

       

</div>

# See Also

ReflectionParameter::getClass
