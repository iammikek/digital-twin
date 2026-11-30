<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isxdigit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isxdigit

Check if code point is a hexadecimal digit

# Description

    bool IntlChar::isxdigit(int $codepoint)

Determines whether the specified code point is a hexadecimal digit.

`true` for characters with general category "Nd" (decimal digit numbers) as well as Latin letters a-f and A-F in both ASCII and Fullwidth ASCII. (That is, for letters with code points 0041..0046, 0061..0066, FF21..FF26, FF41..FF46.)

This is equivalent to `IntlChar::digit($codepoint, 16) >= 0`.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a hexadecimal character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isxdigit("A"));
var_dump(IntlChar::isxdigit("1"));
var_dump(IntlChar::isxdigit("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)

       

</div>

# Notes

> [!NOTE]
> In order to narrow the definition of hexadecimal digits to only ASCII characters use:
>
> ```
>     
> <?php
> $isASCIIHexadecimal = IntlChar::ord($codepoint) <= 0x7F && IntlChar::isxdigit($codepoint);
> ?>
>
>    
> ```

# See Also

`IntlChar::isdigit`, `ctype_xdigit`
