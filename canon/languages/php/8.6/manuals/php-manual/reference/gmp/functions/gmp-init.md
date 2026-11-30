<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_init

Create GMP number

# Description

    GMP gmp_init(int $num, [int $base = 0])

Creates a GMP number from an integer or string.

# Parameters

`num`  
An integer or a string. The string representation can be decimal, hexadecimal, octal, or binary. Any whitespace in the input string is ignored.

`base`  
The base to use for converting a `string` representation.

An explicit base can be between `2` and `62`. For bases up to `36`, case is ignored; upper-case and lower-case letters have the same value. For bases `37` to `62`, upper-case letter represent the values `10` to `35` and lower-case letter represent the values `36` to `61`.

If `base` is `0` then the actual base is determined from the leading characters of `num`. If the first two characters are `0x` or `0X`, the string is interpreted as a hexadecimal integer. If the first two characters are `0b` or `0B`, the string is interpreted as a binary integer. If the first two characters are `0o` or `0O`, the string is interpreted as an octal integer. Moreover, if the first character is `0` the string is also interpreted as an octal integer. In all other cases, the string is interpreted as a decimal integer.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Support for explicit octal prefixes `0o` and `0O` has been added for `num` strings. Interpretation of such prefixes when `base` is `0` has also been added. |

# Examples

<div class="example">

<div class="title">

Creating GMP number

</div>

```
<?php
$a = gmp_init(123456);
$b = gmp_init("0xFFFFDEBACDFEDF7200");
$c = gmp_init("0xFFFFD EBACDFEDF7200");
$d = gmp_init("FFFFD EBACDFEDF7200", 16);
$e = gmp_init("123456789 00000");
?>

    
```

</div>

# Notes

> [!NOTE]
> It is not necessary to call this function in order to use integers or strings in place of GMP numbers in GMP functions (such as with `gmp_add`). Function arguments are automatically converted to GMP numbers, if such conversion is possible and needed, using the same rules as `gmp_init`.

# See Also

GMP::\_\_construct
