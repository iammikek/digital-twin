<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::\_\_construct

Construct a new array object

# Description

<div data-wrapper="1" role="ArrayObject">

public

</div>

<div data-wrapper="1" role="ArrayObject">

ArrayObject::\_\_construct

</div>

<div data-wrapper="1" role="ArrayObject">

array

</div>

<div data-wrapper="1" role="ArrayObject">

object

</div>

<div data-wrapper="1" role="ArrayObject">

array

</div>

<div data-wrapper="1" role="ArrayObject">

\[\]

</div>

<div data-wrapper="1" role="ArrayObject">

int

</div>

<div data-wrapper="1" role="ArrayObject">

flags

</div>

<div data-wrapper="1" role="ArrayObject">

0

</div>

<div data-wrapper="1" role="ArrayObject">

string

</div>

<div data-wrapper="1" role="ArrayObject">

iteratorClass

</div>

<div data-wrapper="1" role="ArrayObject">

ArrayIterator::class

</div>

This constructs a new array `object`.

> [!WARNING]
> As of PHP 8.5.0, passing an enum as the `array` parameter throws an InvalidArgumentException. Modifying the `$name` or `$value` properties of an enum would break engine assumptions.

# Parameters

`array`  
The `array` parameter accepts an `array` or an `object`. Passing an `object` is deprecated as of PHP 8.5.0.

`flags`  
Flags to control the behaviour of the `ArrayObject` object. See ArrayObject::setFlags.

`iteratorClass`  
Specify the class that will be used for iteration of the `ArrayObject` object. The class must be a subtype of the `ArrayIterator` class.

# Errors/Exceptions

As of PHP 8.5.0, throws an InvalidArgumentException if `array` is an enum.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Passing an enum as `array` now throws an InvalidArgumentException. |
| 8.5.0 | Passing an `object` as `array` is deprecated. |

# Examples

<div class="example">

<div class="title">

`ArrayObject::__construct` example

</div>

```
<?php

$array = [
    '1' => 'one',
    '2' => 'two',
    '3' => 'three'
];

$arrayobject = new ArrayObject($array);

var_dump($arrayobject);

?>

    
```

    object(ArrayObject)#1 (1) {
      ["storage":"ArrayObject":private]=>
      array(3) {
        [1]=>
        string(3) "one"
        [2]=>
        string(3) "two"
        [3]=>
        string(5) "three"
      }
    }

        

</div>

# See Also

ArrayObject::setFlags

ArrayObject::getArrayCopy

ArrayIterator::\_\_construct
