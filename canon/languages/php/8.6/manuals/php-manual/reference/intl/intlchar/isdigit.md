<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isdigit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isdigit

Check if code point is a digit character

# Description

    bool IntlChar::isdigit(int $codepoint)

Determines whether the specified code point is a digit character.

`true` for characters with general category "Nd" (decimal digit numbers). Beginning with Unicode 4, this is the same as testing for the Numeric_Type of Decimal.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a digit character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isdigit("A"));
var_dump(IntlChar::isdigit("1"));
var_dump(IntlChar::isdigit("\t"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::isalpha`, `IntlChar::isalnum`, `IntlChar::isxdigit`, `ctype_digit`
