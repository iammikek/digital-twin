<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-repeat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_repeat

Repeat a string

# Description

    string str_repeat(string $string, int $times)

Returns `string` repeated `times` times.

# Parameters

`string`  
The string to be repeated.

`times`  
Number of times the `string` string should be repeated.

`times` has to be greater than or equal to 0. If the `times` is set to 0, the function will return an empty string.

# Return Values

Returns the repeated string.

# Errors/Exceptions

Throws a ValueError if `times` is less than `0`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `times` is less than `0`. Previously, an `E_WARNING` was raised and `null` was returned. |

# Examples

<div class="example">

<div class="title">

`str_repeat` example

</div>

```
<?php
echo str_repeat("-=", 10);
?>

    
```

    -=-=-=-=-=-=-=-=-=-=

        

</div>

# See Also

[for](#control-structures.for), `str_pad`, `substr_count`
