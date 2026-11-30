<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::\_\_construct

Construct

# Description

<div data-wrapper="1" role="ReflectionParameter">

public

</div>

<div data-wrapper="1" role="ReflectionParameter">

ReflectionParameter::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionParameter">

string

</div>

<div data-wrapper="1" role="ReflectionParameter">

array

</div>

<div data-wrapper="1" role="ReflectionParameter">

object

</div>

<div data-wrapper="1" role="ReflectionParameter">

function

</div>

<div data-wrapper="1" role="ReflectionParameter">

int

</div>

<div data-wrapper="1" role="ReflectionParameter">

string

</div>

<div data-wrapper="1" role="ReflectionParameter">

param

</div>

Constructs a `ReflectionParameter` instance.

# Parameters

`function`  
The function to reflect parameters from.

`param`  
Either an `int` specifying the position of the parameter (starting with zero), or the parameter name as `string`.

# Examples

<div class="example">

<div class="title">

Using the `ReflectionParameter` class

</div>

```
<?php
function foo($a, $b, $c) { }
function bar(Exception $a, &$b, $c) { }
function baz(ReflectionFunction $a, $b = 1, $c = null) { }
function abc() { }

$reflect = new ReflectionFunction('foo');

echo $reflect;

foreach ($reflect->getParameters() as $i => $param) {
    printf(
        "-- Parameter #%d: %s {\n".
        "   Class: %s\n".
        "   Allows NULL: %s\n".
        "   Passed to by reference: %s\n".
        "   Is optional?: %s\n".
        "}\n",
        $i, // $param->getPosition() can be used
        $param->getName(),
        var_export($param->getClass(), 1),
        var_export($param->allowsNull(), 1),
        var_export($param->isPassedByReference(), 1),
        $param->isOptional() ? 'yes' : 'no'
    );
}
?>

    
```

    Function [ <user> function foo ] {
      @@ /Users/philip/cvs/phpdoc/a 2 - 2

      - Parameters [3] {
        Parameter #0 [ <required> $a ]
        Parameter #1 [ <required> $b ]
        Parameter #2 [ <required> $c ]
      }
    }
    -- Parameter #0: a {
       Class: NULL
       Allows NULL: true
       Passed to by reference: false
       Is optional?: no
    }
    -- Parameter #1: b {
       Class: NULL
       Allows NULL: true
       Passed to by reference: false
       Is optional?: no
    }
    -- Parameter #2: c {
       Class: NULL
       Allows NULL: true
       Passed to by reference: false
       Is optional?: no
    }

        

</div>

# See Also

ReflectionFunctionAbstract::getParameters, ReflectionFunction::\_\_construct, ReflectionMethod::\_\_construct, [Constructors](#language.oop5.decon.constructor)
