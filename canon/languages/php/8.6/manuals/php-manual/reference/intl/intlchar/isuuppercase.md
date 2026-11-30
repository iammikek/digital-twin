<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isuuppercase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isUUppercase

Check if code point has the Uppercase Unicode property

# Description

    bool IntlChar::isUUppercase(int $codepoint)

Check if a code point has the Uppercase Unicode property.

This is the same as `IntlChar::hasBinaryProperty($codepoint, IntlChar::PROPERTY_UPPERCASE)`

> [!NOTE]
> This is different than `IntlChar::isupper` and will return `true` for more characters.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` has the Uppercase Unicode property, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isUUppercase("A"));
var_dump(IntlChar::isUUppercase("a"));
var_dump(IntlChar::isUUppercase("Φ"));
var_dump(IntlChar::isUUppercase("φ"));
var_dump(IntlChar::isUUppercase("1"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isupper`, `IntlChar::hasBinaryProperty`, `IntlChar::PROPERTY_UPPERCASE`
