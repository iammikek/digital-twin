<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/empty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

empty

Determine whether a variable is empty

# Description

    bool empty(mixed $var)

Determine whether a variable is considered to be empty. A variable is considered empty if it does not exist or if its value equals `false`. `empty` does not generate a warning if the variable does not exist.

# Parameters

`var`  
Variable to be checked

No warning is generated if the variable does not exist. That means `empty` is essentially the concise equivalent to `!isset($var) || $var == false`. This also applies to nested structures, such as a multidimensional array or chained properties.

# Return Values

Returns `true` if `var` does not exist or has a value that is empty or equal to zero, aka falsey, see [conversion to boolean](#language.types.boolean.casting). Otherwise returns `false`.

# Examples

<div class="example">

<div class="title">

A simple `empty` / `isset` comparison.

</div>

```
<?php
$var = 0;

// Evaluates to true because $var is empty
if (empty($var)) {
    echo '$var is either 0, empty, or not set at all';
}

// Evaluates as true because $var is set
if (isset($var)) {
    echo '$var is set even though it is empty';
}
?>

    
```

</div>

<div class="example">

<div class="title">

`empty` on String Offsets

</div>

```
<?php
$expected_array_got_string = 'somestring';
var_dump(empty($expected_array_got_string['some_key']));
var_dump(empty($expected_array_got_string[0]));
var_dump(empty($expected_array_got_string['0']));
var_dump(empty($expected_array_got_string['0.5']));
var_dump(empty($expected_array_got_string['0 Mostel']));
?>

   
```

    bool(true)
    bool(false)
    bool(false)
    bool(true)
    bool(true)

       

</div>

<div class="example">

<div class="title">

`empty` on multidimensional arrays

</div>

```
<?php
$multidimensional = [
    'some' => [
        'deep' => [
            'nested' => 'value'
        ]
    ]
];

if (!empty($multidimensional['some']['some']['nested'])) {
    $someVariable = $multidimensional['some']['deep']['nested'];
}

var_dump(empty($multidimensional['some-undefined-key']));
var_dump(empty($multidimensional['some']['deep']['unknown']));
var_dump(empty($multidimensional['some']['deep']['nested']));
?>

   
```

    bool(true)
    bool(true)
    bool(false)

       

</div>

# Notes

> [!NOTE]
> When using `empty` on inaccessible object properties, the [\_\_isset()](#object.isset) overloading method will be called, if declared.

> [!NOTE]
> When using `empty` on a property that has a `get` hook, the hook is called and the value it returns is checked. See [property hooks](#language.oop5.property-hooks.isset-unset) for details.

# See Also

`isset`, [\_\_isset()](#object.isset), `unset`, `array_key_exists`, `count`, `strlen`, [The type comparison tables](#types.comparisons)
