<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/defined.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

defined

Checks whether a constant with the given name exists

# Description

    bool defined(string $constant_name)

Checks whether a constant with the given `constant_name` is defined.

This function works also with [class constants](#language.oop5.constants) and [enum cases](#language.types.enumerations).

> [!NOTE]
> If you want to see if a variable exists, use `isset` as `defined` only applies to [constants](#language.constants). If you want to see if a function exists, use `function_exists`.

# Parameters

`constant_name`  
The constant name.

> [!NOTE]
> `defined` takes the name as an ordinary `string` and does not resolve it against the current [namespace](#language.namespaces.dynamic): the name is looked up in the global namespace, so an unqualified name may silently report on a different constant from the one the same bare identifier would refer to. To check whether a constant declared in a namespace is defined, the namespace must be part of the name, as in `defined('My\Namespace\MYCONST')` or `defined(__NAMESPACE__ . '\MYCONST')`. Because the name is a plain string, aliases introduced by `use` statements and the `namespace\` prefix are not applied to it. In a double-quoted string the namespace separators must be escaped, as in `"My\\Namespace\\MYCONST"`. The namespace part of the name is case-insensitive, the constant name is not.

# Return Values

Returns `true` if the named constant given by `constant_name` has been defined, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Checking Constants

</div>

```
<?php

/* Note the use of quotes, this is important. This example is checking
 * if the string 'TEST' is the name of a constant named TEST */
if (defined('TEST')) {
    echo TEST;
}


interface bar {
    const test = 'foobar!';
}

class foo {
    const test = 'foobar!';
}

var_dump(defined('bar::test')); // bool(true)
var_dump(defined('foo::test')); // bool(true)

?>

    
```

</div>

<div class="example">

<div class="title">

Checking Enum Cases (as of PHP 8.1.0)

</div>

```
<?php

enum Suit
{
    case Hearts;
    case Diamonds;
    case Clubs;
    case Spades;
}

var_dump(defined('Suit::Hearts')); // bool(true)

?>

    
```

</div>

# See Also

`define`, `constant`, `get_defined_constants`, `function_exists`, The section on [Constants](#language.constants)
