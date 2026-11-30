<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isdefined.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isdefined

Check whether the code point is defined

# Description

    bool IntlChar::isdefined(int $codepoint)

Determines whether the specified code point is "defined", which usually means that it is assigned a character.

`true` for general categories other than "Cn" (other, not assigned).

> [!NOTE]
> Note that non-character code points (e.g., U+FDD0) are not "defined" (they are Cn), but surrogate code points are "defined" (Cs).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a defined character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isdefined("A"));
var_dump(IntlChar::isdefined(" "));
var_dump(IntlChar::isdefined("\u{FDD0}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::isdigit`, `IntlChar::isalpha`, `IntlChar::isalnum`, `IntlChar::isupper`, `IntlChar::islower`, `IntlChar::istitle`
