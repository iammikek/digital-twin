<!-- Source: PHP Documentation, php/doc-en, language/types/boolean.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Booleans

The `bool` type only has two values, and is used to express a truth value. It can be either `true` or `false`.

## Syntax

To specify a `bool` literal, use the constants `true` or `false`. Both are case-insensitive.

<div class="informalexample">

```
<?php

$foo = True; // assign the value TRUE to $foo

var_dump($foo); // bool(true)
?>

   
```

</div>

Typically, the result of an [operator](#language.operators) which returns a `bool` value is passed on to a [control structure](#language.control-structures).

<div class="informalexample">

```
<?php

$action = "show_version";
$show_separators = true;

// == is an operator which tests
// equality and returns a boolean
if ($action == "show_version") {
    echo "The version is 1.23";
}

// this is not necessary...
if ($show_separators == TRUE) {
    echo "<hr>\n";
}

// ...because this can be used with exactly the same meaning:
if ($show_separators) {
    echo "<hr>\n";
}
?>

   
```

</div>

## Converting to boolean

To explicitly convert a value to `bool`, use the `(bool)` cast. Generally this is not necessary because when a value is used in a logical context it will be automatically interpreted as a value of type `bool`. For more information see the [Type Juggling](#language.types.type-juggling) page.

When converting to `bool`, the following values are considered `false`:

- the [boolean](#language.types.boolean) `false` itself

- the [integer](#language.types.integer) `0` (zero)

- the [float](#language.types.float)s `0.0` and `-0.0` (zero)

- the empty [string](#language.types.string) `""`, and the [string](#language.types.string) `"0"`

- an [array](#language.types.array) with zero elements

- the unit type [NULL](#language.types.null) (including unset variables)

- Internal objects that overload their casting behaviour to bool. For example, `GMP` objects representing the value `0`.

Every other value is considered `true` (including [resource](#language.types.resource) and `NAN`).

> [!WARNING]
> `-1` is considered `true`, like any other non-zero (whether negative or positive) number!

<div class="example">

<div class="title">

Casting to Boolean

</div>

```
<?php
var_dump((bool) "");        // bool(false)
var_dump((bool) "0");       // bool(false)
var_dump((bool) 1);         // bool(true)
var_dump((bool) -2);        // bool(true)
var_dump((bool) "foo");     // bool(true)
var_dump((bool) 2.3e5);     // bool(true)
var_dump((bool) array(12)); // bool(true)
var_dump((bool) array());   // bool(false)
var_dump((bool) "false");   // bool(true)
?>

   
```

</div>
