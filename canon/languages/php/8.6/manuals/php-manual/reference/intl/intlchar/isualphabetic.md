<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isualphabetic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isUAlphabetic

Check if code point has the Alphabetic Unicode property

# Description

    bool IntlChar::isUAlphabetic(int $codepoint)

Check if a code point has the Alphabetic Unicode property.

This is the same as `IntlChar::hasBinaryProperty($codepoint, IntlChar::PROPERTY_ALPHABETIC)`

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` has the Alphabetic Unicode property, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isUAlphabetic("A"));
var_dump(IntlChar::isUAlphabetic("1"));
var_dump(IntlChar::isUAlphabetic("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isalpha`, `IntlChar::hasBinaryProperty`, `IntlChar::PROPERTY_ALPHABETIC`
