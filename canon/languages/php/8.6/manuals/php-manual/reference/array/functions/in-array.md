<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/in-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

in_array

Checks if a value exists in an array

# Description

    bool in_array(mixed $needle, array $haystack, [bool $strict = false])

Searches for `needle` in `haystack` using loose comparison unless `strict` is set.

# Parameters

`needle`  
The searched value.

> [!NOTE]
> If `needle` is a string, the comparison is done in a case-sensitive manner.

`haystack`  
The array.

`strict`  
If the third parameter `strict` is set to `true` then the `in_array` function will also check the [types](#language.types) of the `needle` in the `haystack`.

> [!NOTE]
> Prior to PHP 8.0.0, a non-numeric `string` `needle` would loosely match a `haystack` value of `0`, and vice versa. As of PHP 8.0.0, the number is converted to a `string` and the two are compared as strings, so only a numeric `string` of the same value still matches.
>
> Non-strict mode nonetheless uses [loose comparison](#types.comparisions-loose), so values of different types can still compare as equal: `true` matches any truthy `string`, and `false` matches both `""` and `"0"`. Unless the types of all values involved are known with certainty, always pass `strict` to force an identity comparison.

# Return Values

Returns `true` if `needle` is found in the array, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`in_array` example

</div>

```
<?php
$os = array("Mac", "NT", "Irix", "Linux");
if (in_array("Irix", $os)) {
    echo "Got Irix";
}
if (in_array("mac", $os)) {
    echo "Got mac";
}
?>

    
```

The second condition fails because `in_array` is case-sensitive, so the program above will display:

    Got Irix

        

</div>

<div class="example">

<div class="title">

`in_array` with strict example

</div>

```
<?php
$a = array('1.10', 12.4, 1.13);

if (in_array('12.4', $a, true)) {
    echo "'12.4' found with strict check\n";
}

if (in_array(1.13, $a, true)) {
    echo "1.13 found with strict check\n";
}
?>

    
```

    1.13 found with strict check

        

</div>

<div class="example">

<div class="title">

`in_array` with an array as needle

</div>

```
<?php
$a = array(array('p', 'h'), array('p', 'r'), 'o');

if (in_array(array('p', 'h'), $a)) {
    echo "'ph' was found\n";
}

if (in_array(array('f', 'i'), $a)) {
    echo "'fi' was found\n";
}

if (in_array('o', $a)) {
    echo "'o' was found\n";
}
?>

    
```

    'ph' was found
    'o' was found

        

</div>

# See Also

`array_search`, `isset`, `array_key_exists`
