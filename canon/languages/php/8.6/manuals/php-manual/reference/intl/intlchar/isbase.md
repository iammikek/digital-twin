<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isbase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isbase

Check if code point is a base character

# Description

    bool IntlChar::isbase(int $codepoint)

Determines whether the specified code point is a base character. `true` for general categories "L" (letters), "N" (numbers), "Mc" (spacing combining marks), and "Me" (enclosing marks).

> [!NOTE]
> This is different from the Unicode definition in chapter 3.5, conformance clause D13, which defines base characters to be all characters (not Cn) that do not graphically combine with preceding characters (M) and that are neither control (Cc) or format (Cf) characters.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a base character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isbase("A"));
var_dump(IntlChar::isbase("1"));
var_dump(IntlChar::isbase("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::isalpha`, `IntlChar::isdigit`
