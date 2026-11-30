<!-- Source: PHP Documentation, php/doc-en, language/operators/type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Type Operators

`instanceof` is used to determine whether a PHP variable is an instantiated object of a certain [class](#language.oop5.basic.class):

<div class="example">

<div class="title">

Using `instanceof` with classes

</div>

```
<?php
class MyClass
{
}

class NotMyClass
{
}
$a = new MyClass;

var_dump($a instanceof MyClass);
var_dump($a instanceof NotMyClass);
?>

   
```

    bool(true)
    bool(false)

       

</div>

`instanceof` can also be used to determine whether a variable is an instantiated object of a class that inherits from a parent class:

<div class="example">

<div class="title">

Using `instanceof` with inherited classes

</div>

```
<?php
class ParentClass
{
}

class MyClass extends ParentClass
{
}

$a = new MyClass;

var_dump($a instanceof MyClass);
var_dump($a instanceof ParentClass);
?>

   
```

    bool(true)
    bool(true)

       

</div>

To check if an object is *not* an instanceof a class, the [logical `not` operator](#language.operators.logical) can be used.

<div class="example">

<div class="title">

Using `instanceof` to check if object is *not* an instanceof a class

</div>

```
<?php
class MyClass
{
}

$a = new MyClass;
var_dump(!($a instanceof stdClass));
?>

   
```

    bool(true)

       

</div>

Lastly, `instanceof` can also be used to determine whether a variable is an instantiated object of a class that implements an [interface](#language.oop5.interfaces):

<div class="example">

<div class="title">

Using `instanceof` with interfaces

</div>

```
<?php
interface MyInterface
{
}

class MyClass implements MyInterface
{
}

$a = new MyClass;

var_dump($a instanceof MyClass);
var_dump($a instanceof MyInterface);
?>

   
```

    bool(true)
    bool(true)

       

</div>

Although `instanceof` is usually used with a literal classname, it can also be used with another object or a string variable:

<div class="example">

<div class="title">

Using `instanceof` with other variables

</div>

```
<?php
interface MyInterface
{
}

class MyClass implements MyInterface
{
}

$a = new MyClass;
$b = new MyClass;
$c = 'MyClass';
$d = 'NotMyClass';

var_dump($a instanceof $b); // $b is an object of class MyClass
var_dump($a instanceof $c); // $c is a string 'MyClass'
var_dump($a instanceof $d); // $d is a string 'NotMyClass'
?>

   
```

    bool(true)
    bool(true)
    bool(false)

       

</div>

instanceof does not throw any error if the variable being tested is not an object, it simply returns `false`. Constants, however, were not allowed prior to PHP 7.3.0.

<div class="example">

<div class="title">

Using `instanceof` to test other variables

</div>

```
<?php
$a = 1;
$b = NULL;
$c = fopen('/tmp/', 'r');
var_dump($a instanceof stdClass); // $a is an integer
var_dump($b instanceof stdClass); // $b is NULL
var_dump($c instanceof stdClass); // $c is a resource
var_dump(FALSE instanceof stdClass);
?>

   
```

    bool(false)
    bool(false)
    bool(false)
    PHP Fatal error:  instanceof expects an object instance, constant given

       

</div>

As of PHP 7.3.0, constants are allowed on the left-hand-side of the `instanceof` operator.

<div class="example">

<div class="title">

Using `instanceof` to test constants

</div>

```
<?php
var_dump(FALSE instanceof stdClass);
?>

   
```

    bool(false)

       

</div>

As of PHP 8.0.0, `instanceof` can now be used with arbitrary expressions. The expression must be wrapped in parentheses and produce a `string`.

<div class="example">

<div class="title">

Using `instanceof` with an arbitrary expression

</div>

```
<?php

class ClassA extends \stdClass {}
class ClassB extends \stdClass {}
class ClassC extends ClassB {}
class ClassD extends ClassA {}

function getSomeClass(): string
{
    return ClassA::class;
}

var_dump(new ClassA instanceof ('std' . 'Class'));
var_dump(new ClassB instanceof ('Class' . 'B'));
var_dump(new ClassC instanceof ('Class' . 'A'));
var_dump(new ClassD instanceof (getSomeClass()));
?>

   
```

    bool(true)
    bool(true)
    bool(false)
    bool(true)

       

</div>

The `instanceof` operator has a functional variant with the `is_a` function.

## See Also

`get_class`, `is_a`
