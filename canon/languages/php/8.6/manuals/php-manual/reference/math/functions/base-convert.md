<!-- Source: PHP Documentation, php/doc-en, reference/math/functions/base-convert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

base_convert

Convert a number between arbitrary bases

# Description

    string base_convert(string $num, int $from_base, int $to_base)

Returns a string containing `num` represented in base `to_base`. The base in which `num` is given is specified in `from_base`. Both `from_base` and `to_base` have to be between 2 and 36, inclusive. Digits in numbers with a base higher than 10 will be represented with the letters a-z, with a meaning 10, b meaning 11 and z meaning 35. The case of the letters doesn't matter, i.e. `num` is interpreted case-insensitively.

> [!WARNING]
> `base_convert` may lose precision on large numbers due to properties related to the internal `float` type used. Please see the [Floating point numbers](#language.types.float) section in the manual for more specific information and limitations.

# Parameters

`num`  
The number to convert. Any invalid characters in `num` are silently ignored. As of PHP 7.4.0 supplying any invalid characters is deprecated.

`from_base`  
The base `num` is in

`to_base`  
The base to convert `num` to

# Return Values

`num` converted to base `to_base`

# Errors/Exceptions

Throws a ValueError if `from_base` or `to_base` is not between `2` and `36`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `from_base` or `to_base` is out of range. Previously, an `E_WARNING` was raised and `false` was returned. |
| 7.4.0 | Passing invalid characters will now generate a deprecation notice. The result will still be computed as if the invalid characters did not exist. |

# Examples

<div class="example">

<div class="title">

`base_convert` example

</div>

```
<?php
$hexadecimal = 'a37334';
echo base_convert($hexadecimal, 16, 2);
?>

    
```

    101000110111001100110100

        

</div>

# See Also

`intval`
