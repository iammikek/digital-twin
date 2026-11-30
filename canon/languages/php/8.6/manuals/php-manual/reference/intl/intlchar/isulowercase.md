<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isulowercase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isULowercase

Check if code point has the Lowercase Unicode property

# Description

    bool IntlChar::isULowercase(int $codepoint)

Check if a code point has the Lowercase Unicode property.

This is the same as `IntlChar::hasBinaryProperty($codepoint, IntlChar::PROPERTY_LOWERCASE)`

> [!NOTE]
> This is different than `IntlChar::islower` and will return `true` for more characters.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` has the Lowercase Unicode property, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isULowercase("A"));
var_dump(IntlChar::isULowercase("a"));
var_dump(IntlChar::isULowercase("Φ"));
var_dump(IntlChar::isULowercase("φ"));
var_dump(IntlChar::isULowercase("1"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::islower`, `IntlChar::hasBinaryProperty`, `IntlChar::PROPERTY_LOWERCASE`
