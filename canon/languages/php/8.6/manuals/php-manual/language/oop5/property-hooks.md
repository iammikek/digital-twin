<!-- Source: PHP Documentation, php/doc-en, language/oop5/property-hooks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Property Hooks

Property hooks, also known as "property accessors" in some other languages, are a way to intercept and override the read and write behavior of a property. This functionality serves two purposes:

1.  It allows for properties to be used directly, without get- and set- methods, while leaving the option open to add additional behavior in the future. That renders most boilerplate get/set methods unnecessary, even without using hooks.

2.  It allows for properties that describe an object without needing to store a value directly.

There are two hooks available on non-static properties: `get` and `set`. They allow overriding the read and write behavior of a property, respectively. Hooks are available for both typed and untyped properties.

A property may be "backed" or "virtual". A backed property is one that actually stores a value. Any property that has no hooks is backed. A virtual property is one that has hooks and those hooks do not interact with the property itself. In this case, the hooks are effectively the same as methods, and the object does not use any space to store a value for that property.

Property hooks are incompatible with `readonly` properties. If there is a need to restrict access to a `get` or `set` operation in addition to altering its behavior, use [asymmetric property visibility](#language.oop5.visibility-members-aviz).

> [!NOTE]
> Property hooks were introduced in PHP 8.4.

## Basic Hook Syntax

The general syntax for declaring a hook is as follows.

<div class="example">

<div class="title">

Property hooks (full version)

</div>

```
<?php
class Example
{
    private bool $modified = false;

    public string $foo = 'default value' {
        get {
            if ($this->modified) {
                return $this->foo . ' (modified)';
            }
            return $this->foo;
        }
        set(string $value) {
            $this->foo = strtolower($value);
            $this->modified = true;
        }
    }
}

$example = new Example();
$example->foo = 'changed';
print $example->foo;
?>

   
```

</div>

The `$foo` property ends in `{}`, rather than a semicolon. That indicates the presence of hooks. Both a `get` and `set` hook are defined, although it is allowed to define only one or the other. Both hooks have a body, denoted by `{}`, that may contain arbitrary code.

The `set` hook additionally allows specifying the type and name of an incoming value, using the same syntax as a method. The type must be either the same as the type of the property, or [contravariant](#language.oop5.variance.contravariance) (wider) to it. For instance, a property of type `string` could have a `set` hook that accepts `stringStringable`, but not one that only accepts `array`.

At least one of the hooks references `$this->foo`, the property itself. That means the property will be "backed". When calling `$example->foo = 'changed'`, the provided string will be first cast to lowercase, then saved to the backing value. When reading from the property, the previously saved value may conditionally be appended with additional text.

There are a number of shorthand syntax variants as well to handle common cases.

If the `get` hook is a single expression, then the `{}` may be omitted and replaced with an arrow expression.

<div class="example">

<div class="title">

Property get expression

</div>

This example is equivalent to the previous.

```
<?php
class Example
{
    private bool $modified = false;

    public string $foo = 'default value' {
        get => $this->foo . ($this->modified ? ' (modified)' : '');

        set(string $value) {
            $this->foo = strtolower($value);
            $this->modified = true;
        }
    }
}
?>

   
```

</div>

If the `set` hook's parameter type is the same as the property type (which is typical), it may be omitted. In that case, the value to set is automatically given the name `$value`.

<div class="example">

<div class="title">

Property set defaults

</div>

This example is equivalent to the previous.

```
<?php
class Example
{
    private bool $modified = false;

    public string $foo = 'default value' {
        get => $this->foo . ($this->modified ? ' (modified)' : '');

        set {
            $this->foo = strtolower($value);
            $this->modified = true;
        }
    }
}
?>

   
```

</div>

If the `set` hook is only setting a modified version of the passed in value, then it may also be simplified to an arrow expression. The value the expression evaluates to will be set on the backing value.

<div class="example">

<div class="title">

Property set expression

</div>

```
<?php
class Example
{
    private bool $modified = false;

    public string $foo = 'default value' {
        get => $this->foo . ($this->modified ? ' (modified)' : '');
        set => strtolower($value);
    }
}
?>

   
```

</div>

This example is not quite equivalent to the previous, as it does not also modify `$this->modified`. If multiple statements are needed in the set hook body, use the braces version.

A property may implement zero, one, or both hooks as the situation requires. All shorthand versions are mutually-independent. That is, using a short-get with a long-set, a short-set with an explicit type, and so on is all valid.

On a backed property, omitting a `get` or `set` hook means the default read or write behavior will be used.

> [!NOTE]
> Hooks can be defined when using [constructor property promotion](#language.oop5.decon.constructor.promotion). However, when doing so, values provided to the constructor must match the type associated with the property, regardless of what the `set` hook might allow.
>
> Consider the following:
>
> ```
> <?php
> class Example
> {
>     public function __construct(
>         public private(set) DateTimeInterface $created {
>             set (string|DateTimeInterface $value) {
>                 if (is_string($value)) {
>                     $value = new DateTimeImmutable($value);
>                 }
>                 $this->created = $value;
>             }
>         },
>     ) {
>     }
> }
>
>    
> ```
>
> Internally, the engine decomposes this to the following:
>
> ```
> <?php
> class Example
> {
>     public private(set) DateTimeInterface $created {
>         set (string|DateTimeInterface $value) {
>             if (is_string($value)) {
>                 $value = new DateTimeImmutable($value);
>             }
>             $this->created = $value;
>         }
>     }
>
>     public function __construct(
>         DateTimeInterface $created,
>     ) {
>         $this->created = $created;
>     }
> }
>
>    
> ```
>
> Any attempts to set the property outside the constructor will allow either `string` or DateTimeInterface values, but the constructor will only allow DateTimeInterface. This is because the defined type for the property (DateTimeInterface) is used as the parameter type within the constructor signature, regardless of what the `set` hook allows.
>
> If this kind of behavior is needed from the constructor, constructor property promotion cannot be used.

## Virtual properties

Virtual properties are properties that have no backing value. A property is virtual if neither its `get` nor `set` hook references the property itself using exact syntax. That is, a property named `$foo` whose hook contains `$this->foo` will be backed. But the following is not a backed property, and will error:

<div class="example">

<div class="title">

Invalid virtual property

</div>

```
<?php
class Example
{
    public string $foo {
        get {
            $temp = __PROPERTY__;
            return $this->$temp; // Doesn't refer to $this->foo, so it doesn't count.
        }
    }
}
?>

   
```

</div>

For virtual properties, if a hook is omitted then that operation does not exist and trying to use it will produce an error. Virtual properties take up no memory space in an object. Virtual properties are suited for "derived" properties, such as those that are the combination of two other properties.

<div class="example">

<div class="title">

Virtual property

</div>

```
<?php
class Rectangle
{
    // A virtual property.
    public int $area {
        get => $this->h * $this->w;
    }

    public function __construct(public int $h, public int $w) {}
}

$s = new Rectangle(4, 5);
print $s->area; // prints 20
$s->area = 30; // Error, as there is no set operation defined.
?>

   
```

</div>

Defining both a `get` and `set` hook on a virtual property is also allowed.

## Scoping

All hooks operate in the scope of the object being modified. That means they have access to all public, private, or protected methods of the object, as well as any public, private, or protected properties, including properties that may have their own property hooks. Accessing another property from within a hook does not bypass the hooks defined on that property.

The most notable implication of this is that non-trivial hooks may sub-call to an arbitrarily complex method if they wish.

<div class="example">

<div class="title">

Calling a method from a hook

</div>

```
<?php
class Person {
    public string $phone {
        set => $this->sanitizePhone($value);
    }

    private function sanitizePhone(string $value): string {
        $value = ltrim($value, '+');
        $value = ltrim($value, '1');

        if (!preg_match('/\d\d\d\-\d\d\d\-\d\d\d\d/', $value)) {
            throw new \InvalidArgumentException();
        }
        return $value;
    }
}
?>

   
```

</div>

## References

Because the presence of hooks intercepts the read and write process for properties, they cause issues when acquiring a reference to a property or with indirect modification, such as `$this->arrayProp['key'] = 'value';`. That is because any attempted modification of the value by reference would bypass a set hook, if one is defined.

In the rare case that getting a reference to a property that has hooks defined is necessary, the `get` hook may be prefixed with `&` to cause it to return by reference. Defining both `get` and `&get` on the same property is a syntax error.

Defining both `&get` and `set` hooks on a backed property is not allowed. As noted above, writing to the value returned by reference would bypass the `set` hook. On virtual properties, there is no necessary common value shared between the two hooks, so defining both is allowed.

Writing to an index of an array property also involves an implicit reference. For that reason, writing to a backed array property with hooks defined is allowed if and only if it defines only a `&get` hook. On a virtual property, writing to the array returned from either `get` or `&get` is legal, but whether that has any impact on the object depends on the hook implementation.

Overwriting the entire array property is fine, and behaves the same as any other property. Only working with elements of the array requires special care.

## `isset`, `empty` and `unset`

When `isset` or `empty` is used on a property that has a `get` hook, the hook is called and the value it returns is checked instead of the backing value of the property. `isset` returns `true` if that value is not `null`, and `empty` returns `true` if that value is equal to `false`. This is intentional: a `get` hook may compute or initialize the value when it is read, so code outside the hooks of the property cannot observe the backing value directly.

As a consequence, if the `get` hook reads a backing value that has not been initialized, using `isset` or `empty` on the property throws an Error, just like reading the property does. The same applies to the [null coalescing operator](#language.operators.comparison.coalesce).

<div class="example">

<div class="title">

`isset` on a property with a `get` hook

</div>

```
<?php
class Article
{
    public ?string $title = null {
        get => $this->title ?? 'Untitled';
    }

    public string $author {
        get => ucfirst($this->author);
        set => $this->author = $value;
    }
}

$article = new Article();

// The backing value is null, but the get hook returns 'Untitled'.
var_dump(isset($article->title));

// The get hook reads an uninitialized backing value.
try {
    var_dump(isset($article->author));
} catch (Error $e) {
    echo $e->getMessage(), "\n";
}
?>

   
```

    bool(true)
    Typed property Article::$author must not be accessed before initialization

       

</div>

If a backed property has no `get` hook, `isset` and `empty` check the backing value directly, as they do for a property without hooks. On a virtual property that has no `get` hook, they throw an Error, because the property cannot be read.

Inside the hooks of a property, `$this->propName` refers to the backing value of that property, so `isset($this->propName)` checks the backing value directly. A `get` hook can use this to handle an uninitialized backing value. Often, it is simpler to give the property a default value, such as `null`.

<div class="example">

<div class="title">

Handling an uninitialized backing value

</div>

```
<?php
class Article
{
    // Initializing the backing value avoids the error.
    public ?string $subtitle = null {
        get => $this->subtitle !== null ? ucfirst($this->subtitle) : null;
    }

    // The get hook checks its own backing value.
    public string $author {
        get => isset($this->author) ? ucfirst($this->author) : 'Anonymous';
        set => $this->author = $value;
    }
}

$article = new Article();

var_dump(isset($article->subtitle));
var_dump(isset($article->author));
var_dump($article->author);
?>

   
```

    bool(false)
    bool(true)
    string(9) "Anonymous"

       

</div>

A property that has hooks cannot be unset. Using `unset` on it throws an Error, whether the property is backed or virtual, and even when `unset` is called from inside the class or one of its hooks.

<div class="example">

<div class="title">

`unset` on a property with hooks

</div>

```
<?php
class Rectangle
{
    public int $area {
        get => $this->h * $this->w;
    }

    public function __construct(public int $h, public int $w) {}
}

$r = new Rectangle(4, 5);

try {
    unset($r->area);
} catch (Error $e) {
    echo $e->getMessage(), "\n";
}
?>

   
```

    Cannot unset hooked property Rectangle::$area

       

</div>

## Inheritance

### Final hooks

Hooks may also be declared [final](#language.oop5.final), in which case they may not be overridden.

<div class="example">

<div class="title">

Final hooks

</div>

```
<?php
class User
{
    public string $username {
        final set => strtolower($value);
    }
}

class Manager extends User
{
    public string $username {
        // This is allowed
        get => strtoupper($this->username);

        // But this is NOT allowed, because set is final in the parent.
        set => strtoupper($value);
    }
}
?>

    
```

</div>

A property may also be declared [final](#language.oop5.final). A final property may not be redeclared by a child class in any way, which precludes altering hooks or widening its access.

Declaring hooks final on a property that is declared final is redundant, and will be silently ignored. This is the same behavior as final methods.

A child class may define or redefine individual hooks on a property by redefining the property and just the hooks it wishes to override. A child class may also add hooks to a property that had none. This is essentially the same as if the hooks were methods.

<div class="example">

<div class="title">

Hook inheritance

</div>

```
<?php
class Point
{
    public int $x;
    public int $y;
}

class PositivePoint extends Point
{
    public int $x {
        set {
            if ($value < 0) {
                throw new \InvalidArgumentException('Too small');
            }
            $this->x = $value;
        }
    }
}
?>

    
```

</div>

Each hook overrides parent implementations independently of each other. If a child class adds hooks, any default value set on the property is removed, and must be redeclared. That is consistent with how inheritance works on hook-less properties.

### Accessing parent hooks

A hook in a child class may access the parent class's property using the `parent::$prop` keyword, followed by the desired hook. For example, `parent::$propName::get()`. It may be read as "access the `prop` defined on the parent class, and then run its get operation" (or set operation, as appropriate).

If not accessed this way, the parent class's hook is ignored. This behavior is consistent with how all methods work. This also offers a way to access the parent class's storage, if any. If there is no hook on the parent property, its default get/set behavior will be used. Hooks may not access any other hook except their own parent on their own property.

The example above could be rewritten as follows, which would allow for the `Point` class to add its own `set` hook in the future without issues (in the previous example, a hook added to the parent class would be ignored in the child).

<div class="example">

<div class="title">

Parent hook access (set)

</div>

```
<?php
class Point
{
    public int $x;
    public int $y;
}

class PositivePoint extends Point
{
    public int $x {
        set {
            if ($value < 0) {
                throw new \InvalidArgumentException('Too small');
            }
            parent::$x::set($value);
        }
    }
}
?>

    
```

</div>

An example of overriding only a get hook could be:

<div class="example">

<div class="title">

Parent hook access (get)

</div>

```
<?php
class Strings
{
    public string $val;
}

class CaseFoldingStrings extends Strings
{
    public bool $uppercase = true;

    public string $val {
        get => $this->uppercase
            ? strtoupper(parent::$val::get())
            : strtolower(parent::$val::get());
    }
}
?>

    
```

</div>

## Serialization

PHP has a number of different ways in which an object may be serialized, either for public consumption or for debugging purposes. The behavior of hooks varies depending on the use case. In some cases, the raw backing value of a property will be used, bypassing any hooks. In others, the property will be read or written "through" the hook, just like any other normal read/write action.

var_dump

: Use raw value

serialize

: Use raw value

unserialize

: Use raw value

\_\_serialize()

/

\_\_unserialize()

: Custom logic, uses get/set hook

Array casting: Use raw value

var_export

: Use get hook

json_encode

: Use get hook

JsonSerializable

: Custom logic, uses get hook

get_object_vars

: Use get hook

get_mangled_object_vars

: Use raw value
