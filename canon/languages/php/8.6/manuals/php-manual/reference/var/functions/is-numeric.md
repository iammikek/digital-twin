<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-numeric.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_numeric

Finds whether a variable is a number or a numeric string

# Description

    bool is_numeric(mixed $value)

Determines if the given variable is a number or a [numeric string](#language.types.numeric-strings).

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is a number or a [numeric string](#language.types.numeric-strings), `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Numeric strings ending with whitespace (`"42 "`) will now return `true`. Previously, `false` was returned instead. |

# Examples

<div class="example">

<div class="title">

`is_numeric` examples

</div>

```
<?php
$tests = array(
    "42",
    1337,
    0x539,
    02471,
    0b10100111001,
    1337e0,
    "0x539",
    "02471",
    "0b10100111001",
    "1337e0",
    "not numeric",
    array(),
    9.1,
    null,
    '',
);

foreach ($tests as $element) {
    if (is_numeric($element)) {
        echo var_export($element, true) . " is numeric", PHP_EOL;
    } else {
        echo var_export($element, true) . " is NOT numeric", PHP_EOL;
    }
}
?>

    
```

    '42' is numeric
    1337 is numeric
    1337 is numeric
    1337 is numeric
    1337 is numeric
    1337.0 is numeric
    '0x539' is NOT numeric
    '02471' is numeric
    '0b10100111001' is NOT numeric
    '1337e0' is numeric
    'not numeric' is NOT numeric
    array (
    ) is NOT numeric
    9.1 is numeric
    NULL is NOT numeric
    '' is NOT numeric

        

</div>

<div class="example">

<div class="title">

`is_numeric` with whitespace

</div>

```
     
<?php
$tests = [
    " 42",
    "42 ",
    "\u{A0}9001", // non-breaking space
    "9001\u{A0}", // non-breaking space
];

foreach ($tests as $element) {
    if (is_numeric($element)) {
        echo var_export($element, true) . " is numeric", PHP_EOL;
    } else {
        echo var_export($element, true) . " is NOT numeric", PHP_EOL;
    }
}
?>

    
```

         
    ' 42' is numeric
    '42 ' is numeric
    ' 9001' is NOT numeric
    '9001 ' is NOT numeric

        

         
    ' 42' is numeric
    '42 ' is NOT numeric
    ' 9001' is NOT numeric
    '9001 ' is NOT numeric

        

</div>

# See Also

[Numeric strings](#language.types.numeric-strings), `ctype_digit`, `is_bool`, `is_null`, `is_float`, `is_int`, `is_string`, `is_object`, `is_array`, `filter_var`
