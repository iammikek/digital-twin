<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/islower.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::islower

Check if code point is a lowercase letter

# Description

    bool IntlChar::islower(int $codepoint)

Determines whether the specified code point has the general category "Ll" (lowercase letter).

> [!NOTE]
> This misses some characters that are also lowercase but have a different general category value. In order to include those, use `IntlChar::isULowercase`.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is an Ll lowercase letter, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::islower("A"));
var_dump(IntlChar::islower("a"));
var_dump(IntlChar::islower("Φ"));
var_dump(IntlChar::islower("φ"));
var_dump(IntlChar::islower("1"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::isupper`, `IntlChar::istitle`, `IntlChar::tolower`, `IntlChar::toupper`, `IntlChar::PROPERTY_LOWERCASE`, `ctype_lower`
