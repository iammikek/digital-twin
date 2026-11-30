<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isupper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isupper

Check if code point has the general category "Lu" (uppercase letter)

# Description

    bool IntlChar::isupper(int $codepoint)

Determines whether the specified code point has the general category "Lu" (uppercase letter).

> [!NOTE]
> This misses some characters that are also uppercase but have a different general category value. In order to include those, use `IntlChar::isUUppercase`.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is an Lu uppercase letter, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isupper("A"));
var_dump(IntlChar::isupper("a"));
var_dump(IntlChar::isupper("Φ"));
var_dump(IntlChar::isupper("φ"));
var_dump(IntlChar::isupper("1"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::islower`, `IntlChar::istitle`, `IntlChar::tolower`, `IntlChar::toupper`, `IntlChar::PROPERTY_UPPERCASE`, `ctype_upper`
