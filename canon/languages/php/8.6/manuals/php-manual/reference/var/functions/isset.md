<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/isset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

isset

Determine if a variable is declared and is different than

null

# Description

    bool isset(mixed $var, mixed $vars)

Determine if a variable is considered set, this means if a variable is declared and is different than `null`.

If a variable has been unset with the `unset` function, it is no longer considered to be set.

`isset` will return `false` when checking a variable that has been assigned to `null`. Also note that a null character (`"\0"`) is not equivalent to the PHP `null` constant.

If multiple parameters are supplied then `isset` will return `true` only if all of the parameters are considered set. Evaluation goes from left to right and stops as soon as an unset variable is encountered.

# Parameters

`var`  
The variable to be checked.

`vars`  
Further variables.

# Return Values

Returns `true` if `var` exists and has any value other than `null`. `false` otherwise.

# Examples

<div class="example">

<div class="title">

`isset` Examples

</div>

```
<?php

$var = '';

// This will evaluate to TRUE so the text will be printed.
if (isset($var)) {
    echo "This var is set so I will print.", PHP_EOL;
}

// In the next examples we'll use var_dump to output
// the return value of isset().

$a = "test";
$b = "anothertest";

var_dump(isset($a));      // TRUE
var_dump(isset($a, $b)); // TRUE

unset ($a);

var_dump(isset($a));     // FALSE
var_dump(isset($a, $b)); // FALSE

$foo = NULL;
var_dump(isset($foo));   // FALSE

?>

    
```

</div>

This also work for elements in arrays:

<div class="example">

<div class="title">

Example of `isset` with array elements

</div>

```
<?php

$a = array ('test' => 1, 'hello' => NULL, 'pie' => array('a' => 'apple'));

var_dump(isset($a['test']));            // TRUE
var_dump(isset($a['foo']));             // FALSE
var_dump(isset($a['hello']));           // FALSE

// The key 'hello' equals NULL so is considered unset
// If you want to check for NULL key values then try: 
var_dump(array_key_exists('hello', $a)); // TRUE

// Checking deeper array values
var_dump(isset($a['pie']['a']));        // TRUE
var_dump(isset($a['pie']['b']));        // FALSE
var_dump(isset($a['cake']['a']['b']));  // FALSE

?>

    
```

</div>

<div class="example">

<div class="title">

`isset` on String Offsets

</div>

```
<?php
$expected_array_got_string = 'somestring';
var_dump(isset($expected_array_got_string['some_key']));
var_dump(isset($expected_array_got_string[0]));
var_dump(isset($expected_array_got_string['0']));
var_dump(isset($expected_array_got_string[0.5]));
var_dump(isset($expected_array_got_string['0.5']));
var_dump(isset($expected_array_got_string['0 Mostel']));
?>

   
```

    bool(false)
    bool(true)
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# Notes

> [!WARNING]
> `isset` only works with variables as passing anything else will result in a parse error. For checking if [constants](#language.constants) are set use the `defined` function.

> [!NOTE]
> When using `isset` on inaccessible object properties, the [\_\_isset()](#object.isset) overloading method will be called, if declared.

> [!NOTE]
> When using `isset` on a property that has a `get` hook, the hook is called and the value it returns is checked. See [property hooks](#language.oop5.property-hooks.isset-unset) for details.

# See Also

`empty`, [\_\_isset()](#object.isset), `unset`, `defined`, [the type comparison tables](#types.comparisons), `array_key_exists`, `is_null`, the error control [@](#language.operators.errorcontrol) operator
