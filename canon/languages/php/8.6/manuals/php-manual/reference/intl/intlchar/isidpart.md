<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isidpart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isIDPart

Check if code point is permissible in an identifier

# Description

    bool IntlChar::isIDPart(int $codepoint)

Determines if the specified character is permissible in an identifier.

`true` for characters with general categories "L" (letters), "Nl" (letter numbers), "Nd" (decimal digits), "Mc" and "Mn" (combining marks), "Pc" (connecting punctuation), and u_isIDIgnorable(c).

> [!NOTE]
> This is almost the same as Unicode's ID_Continue (`IntlChar::PROPERTY_ID_CONTINUE`) except that Unicode recommends to ignore Cf which is less than `IntlChar::isIDIgnorable`.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is the code point may occur in an identifier, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isIDPart("A"));
var_dump(IntlChar::isIDPart("$"));
var_dump(IntlChar::isIDPart("\n"));
var_dump(IntlChar::isIDPart("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isIDIgnorable`, `IntlChar::isIDStart`, `IntlChar::PROPERTY_ID_CONTINUE`
