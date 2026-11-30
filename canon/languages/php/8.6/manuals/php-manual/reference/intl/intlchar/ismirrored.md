<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/ismirrored.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isMirrored

Check if code point has the Bidi_Mirrored property

# Description

    bool IntlChar::isMirrored(int $codepoint)

Determines whether the code point has the Bidi_Mirrored property.

This property is set for characters that are commonly used in Right-To-Left contexts and need to be displayed with a "mirrored" glyph.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` has the Bidi_Mirrored property, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isMirrored("A"));
var_dump(IntlChar::isMirrored("<"));
var_dump(IntlChar::isMirrored("("));
?>

   
```

        
    bool(false)
    bool(true)
    bool(true)

       

</div>

# See Also

`IntlChar::charMirror`, `IntlChar::PROPERTY_BIDI_MIRRORED`
