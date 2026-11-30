<!-- Source: PHP Documentation, php/doc-en, language/oop5/properties.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Properties

Class member variables are called *properties*. They may be referred to using other terms such as *fields*, but for the purposes of this reference *properties* will be used. They are defined by using at least one modifier (such as [???](#language.oop5.visibility), [???](#language.oop5.static), or, as of PHP 8.1.0, [readonly](#language.oop5.properties.readonly-properties)), optionally (except for `readonly` properties), as of PHP 7.4, followed by a type declaration, followed by a normal variable declaration. This declaration may include an initialization, but this initialization must be a [constant](#language.constants) value.

> [!NOTE]
> An obsolete way of declaring class properties is by using the `var` keyword instead of a modifier.

> [!NOTE]
> A property declared without a [???](#language.oop5.visibility) modifier will be declared as `public`.

Within class methods non-static properties may be accessed by using `->` (Object Operator): `$this->property` (where `property` is the name of the property). Static properties are accessed by using the `::` (Double Colon): `self::$property`. See [???](#language.oop5.static) for more information on the difference between static and non-static properties.

The pseudo-variable `$this` is available inside any class method when that method is called from within an object context. `$this` is the value of the calling object.

<div class="example">

<div class="title">

Property declarations

</div>

```
<?php
class SimpleClass
{
   public $var1 = 'hello ' . 'world';
   public $var2 = <<<EOD
hello world
EOD;
   public $var3 = 1+2;
   // invalid property declarations:
   public $var4 = self::myStaticMethod();
   public $var5 = $myVar;

   // valid property declarations:
   public $var6 = myConstant;
   public $var7 = [true, false];

   public $var8 = <<<'EOD'
hello world
EOD;

   // Without visibility modifier:
   static $var9;
   readonly int $var10;
}
?>

    
```

</div>

> [!NOTE]
> There are various functions to handle classes and objects. See the [Class/Object Functions](#ref.classobj) reference.

## Type declarations

As of PHP 7.4.0, property definitions can include [???](#language.types.declarations), with the exception of `callable`.

<div class="example">

<div class="title">

Example of typed properties

</div>

```
<?php

class User
{
    public int $id;
    public ?string $name;

    public function __construct(int $id, ?string $name)
    {
        $this->id = $id;
        $this->name = $name;
    }
}

$user = new User(1234, null);

var_dump($user->id);
var_dump($user->name);

?>

     
```

    int(1234)
    NULL

         

</div>

Typed properties must be initialized before accessing, otherwise an `Error` is thrown.

<div class="example">

<div class="title">

Accessing properties

</div>

```
<?php

class Shape
{
    public int $numberOfSides;
    public string $name;

    public function setNumberOfSides(int $numberOfSides): void
    {
        $this->numberOfSides = $numberOfSides;
    }

    public function setName(string $name): void
    {
        $this->name = $name;
    }

    public function getNumberOfSides(): int
    {
        return $this->numberOfSides;
    }

    public function getName(): string
    {
        return $this->name;
    }
}

$triangle = new Shape();
$triangle->setName("triangle");
$triangle->setNumberOfSides(3);
var_dump($triangle->getName());
var_dump($triangle->getNumberOfSides());

$circle = new Shape();
$circle->setName("circle");
var_dump($circle->getName());
var_dump($circle->getNumberOfSides());
?>

     
```

    string(8) "triangle"
    int(3)
    string(6) "circle"

    Fatal error: Uncaught Error: Typed property Shape::$numberOfSides must not be accessed before initialization

         

</div>

## Readonly properties

As of PHP 8.1.0, a property can be declared with the `readonly` modifier, which prevents modification of the property after initialization. Prior to PHP 8.4.0 a `readonly` property is implicitly private-set, and may only be written to from the same class. As of PHP 8.4.0, `readonly` properties are implicitly [`protected(set)`](#language.oop5.visibility-members-aviz), so may be set from child classes. That may be overridden explicitly if desired.

<div class="example">

<div class="title">

Example of readonly properties

</div>

```
<?php

class Test {
   public readonly string $prop;

   public function __construct(string $prop) {
       // Legal initialization.
       $this->prop = $prop;
   }
}

$test = new Test("foobar");
// Legal read.
var_dump($test->prop); // string(6) "foobar"

// Illegal reassignment. It does not matter that the assigned value is the same.
$test->prop = "foobar";
// Error: Cannot modify readonly property Test::$prop
?>

     
```

</div>

> [!NOTE]
> The readonly modifier can only be applied to [typed properties](#language.oop5.properties.typed-properties). A readonly property without type constraints can be created using the [???](#language.types.mixed) type.

> [!NOTE]
> Readonly static properties are not supported.

A readonly property can only be initialized once, and only from the scope where it has been declared. Any other assignment or modification of the property will result in an `Error` exception.

<div class="example">

<div class="title">

Illegal initialization of readonly properties

</div>

```
<?php
class Test1 {
    public readonly string $prop;
}

$test1 = new Test1;
// Illegal initialization outside of private scope.
$test1->prop = "foobar";
// Error: Cannot initialize readonly property Test1::$prop from global scope
?>

     
```

</div>

> [!NOTE]
> Readonly properties can only be initialized by a direct assignment. An uninitialized readonly property cannot be initialized by reference, not even from the scope where it has been declared: passing it to a function parameter that expects to be passed by reference, or assigning it by reference, results in an Error exception.
>
> <div class="informalexample">
>
> ```
> <?php
>
> class Test {
>     public readonly array $matches;
>
>     public function __construct(string $subject) {
>         // Illegal initialization by reference.
>         preg_match('/\d+/', $subject, $this->matches);
>         // Error: Cannot indirectly modify readonly property Test::$matches
>     }
> }
>
> new Test('abc 42');
> ?>
>
>       
> ```
>
> </div>

As of PHP 8.6.0, a readonly property may declare a default value. The default value counts as the initialization of the property, so the property cannot be assigned again, not even from the constructor. This makes it possible to implement a get-only [interface property](#language.oop5.interfaces.properties) with a fixed value, without having to assign it in a constructor. Prior to PHP 8.6.0, declaring a default value on a readonly property resulted in a compile-time error.

<div class="informalexample">

```
<?php

class Test {
    // The default value initializes the property.
    public readonly int $prop = 42;
}

$test = new Test();
var_dump($test->prop); // int(42)

// The property has already been initialized by its default value.
$test->prop = 43;
// Error: Cannot modify readonly property Test::$prop

     
```

</div>

> [!NOTE]
> A default value on a [promoted constructor parameter](#language.oop5.decon.constructor.promotion) is the default value of the parameter, not of the property.

> [!NOTE]
> Readonly properties cannot be `unset` once they are initialized. However, it is possible to unset a readonly property prior to initialization, from the scope where the property has been declared. A readonly property with a default value is initialized when the object is created, and can therefore never be unset.

Modifications are not necessarily plain assignments, all of the following will also result in an `Error` exception:

<div class="informalexample">

```
<?php

class Test {
    public function __construct(
        public readonly int $i = 0,
        public readonly array $ary = [],
    ) {}
}

$test = new Test;
$test->i += 1;
$test->i++;
++$test->i;
$test->ary[] = 1;
$test->ary[0][] = 1;
unset($test->ary[0]);
$ref =& $test->i;
$test->i =& $ref;
byRef($test->i);
foreach ($test as &$prop);
?>

     
```

</div>

However, readonly properties do not preclude interior mutability. Objects (or resources) stored in readonly properties may still be modified internally:

<div class="informalexample">

```
<?php

class Test {
    public function __construct(public readonly object $obj) {}
}

$test = new Test(new stdClass);
// Legal interior mutation.
$test->obj->foo = 1;
// Illegal reassignment.
$test->obj = new stdClass;
?>

     
```

</div>

As of PHP 8.3.0, readonly properties can be reinitialized when cloning an object using the [\_\_clone()](#object.clone) method.

<div class="example">

<div class="title">

Readonly properties and cloning

</div>

```
<?php
class Test1 {
    public readonly ?string $prop;

    public function __clone() {
        $this->prop = null;
    }

    public function setProp(string $prop): void {
        $this->prop = $prop;
    }
}

$test1 = new Test1;
$test1->setProp('foobar');

$test2 = clone $test1;
var_dump($test2->prop); // NULL
?>

     
```

</div>

> [!NOTE]
> As of PHP 8.4.0, indirect modification of a readonly property within [\_\_clone()](#object.clone), such as acquiring a reference to it (`$ref = &$this->prop`), is no longer allowed. This was already forbidden during readonly initialization.

## Dynamic properties

If trying to assign to a non-existent property on an `object`, PHP will automatically create a corresponding property. This dynamically created property will *only* be available on this class instance.

Dynamic properties are supported by [stdClass](#stdclass.intro) and its subclasses. Other classes may enable similar behavior with [AllowDynamicProperties](#allowdynamicproperties.intro) or [property overloading](#language.oop5.overloading).

> [!WARNING]
> Creating a dynamic property is deprecated as of PHP 8.2.0, unless the class is marked with the `#[\AllowDynamicProperties]` attribute. It is recommended to declare the property instead. To handle arbitrary property names, the class should implement the magic methods [\_\_get()](#object.get) and [\_\_set()](#object.set). Marking the class with the attribute remains an option, but is generally considered a last resort.
