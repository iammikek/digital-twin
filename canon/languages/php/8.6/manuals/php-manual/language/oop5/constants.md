<!-- Source: PHP Documentation, php/doc-en, language/oop5/constants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Class Constants

It is possible to define [constants](#language.constants) on a per-class basis. The default visibility of class constants is `public`.

> [!NOTE]
> Class constants can be redefined by a child class. As of PHP 8.1.0, class constants cannot be redefined by a child class if it is defined as [final](#language.oop5.final).

It's also possible for interfaces to have constants. Look at the [interface documentation](#language.oop5.interfaces) for examples.

It's possible to reference the class using a variable. The variable's value can not be a keyword (e.g. `self`, `parent` and `static`).

Note that class constants are allocated once per class, and not for each class instance.

As of PHP 8.3.0, class constants can have a scalar type such as `bool`, `int`, `float`, `string`, or even `array`. When using `array`, the contents can only be other scalar types.

<div class="example">

<div class="title">

Defining and using a constant

</div>

```
<?php
class MyClass
{
    const CONSTANT = 'constant value';

    function showConstant() {
        echo  self::CONSTANT . "\n";
    }
}

echo MyClass::CONSTANT . "\n";

$classname = "MyClass";
echo $classname::CONSTANT . "\n";

$class = new MyClass();
$class->showConstant();

echo $class::CONSTANT."\n";
?>

  
```

</div>

The special `::class` constant allows for fully qualified class name resolution at compile time, this is useful for namespaced classes:

<div class="example">

<div class="title">

Namespaced ::class example

</div>

```
<?php
namespace foo {
    class bar {
    }

    echo bar::class; // foo\bar
}
?>

  
```

</div>

<div class="example">

<div class="title">

Class constant expression example

</div>

```
<?php
const ONE = 1;
class foo {
    const TWO = ONE * 2;
    const THREE = ONE + self::TWO;
    const SENTENCE = 'The value of THREE is '.self::THREE;
}
?>

  
```

</div>

<div class="example">

<div class="title">

Class constant visibility modifiers, as of PHP 7.1.0

</div>

```
<?php
class Foo {
    public const BAR = 'bar';
    private const BAZ = 'baz';
}
echo Foo::BAR, PHP_EOL;
echo Foo::BAZ, PHP_EOL;
?>

  
```

    bar

    Fatal error: Uncaught Error: Cannot access private const Foo::BAZ in …

       

</div>

> [!NOTE]
> As of PHP 7.1.0 visibility modifiers are allowed for class constants.

<div class="example">

<div class="title">

Class constant visibility variance check, as of PHP 8.3.0

</div>

```
<?php

interface MyInterface
{
    public const VALUE = 42;
}

class MyClass implements MyInterface
{
    protected const VALUE = 42;
}
?>

  
```

    Fatal error: Access level to MyClass::VALUE must be public (as in interface MyInterface) …

      

</div>

> [!NOTE]
> As of PHP 8.3.0 visibility variance is checked more strictly. Prior to this version, the visibility of a class constant could be different from the visibility of the constant in the implemented interface.

<div class="example">

<div class="title">

Fetch class constant syntax, as of PHP 8.3.0

</div>

```
<?php
class Foo {
    public const BAR = 'bar';
    private const BAZ = 'baz';
}

$name = 'BAR';
echo Foo::{$name}, PHP_EOL; // bar
?>

  
```

</div>

> [!NOTE]
> As of PHP 8.3.0, class constants can be fetched dynamically using a variable.

<div class="example">

<div class="title">

Assigning types to class constants, as of PHP 8.3.0

</div>

```
<?php

class MyClass {
    public const bool MY_BOOL = true;
    public const int MY_INT = 1;
    public const float MY_FLOAT = 1.01;
    public const string MY_STRING = 'one';
    public const array MY_ARRAY = [self::MY_BOOL, self::MY_INT, self::MY_FLOAT, self::MY_STRING];
}

var_dump(MyClass::MY_BOOL);
var_dump(MyClass::MY_INT);
var_dump(MyClass::MY_FLOAT);
var_dump(MyClass::MY_STRING);
var_dump(MyClass::MY_ARRAY);
?>

  
```

    bool(true)
    int(1)
    float(1.01)
    string(3) "one"
    array(4) {
      [0]=>
      bool(true)
      [1]=>
      int(1)
      [2]=>
      float(1.01)
      [3]=>
      string(3) "one"
    }
       
      

</div>
