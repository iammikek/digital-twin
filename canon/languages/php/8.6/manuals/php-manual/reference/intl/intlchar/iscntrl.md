<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/iscntrl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::iscntrl

Check if code point is a control character

# Description

    bool IntlChar::iscntrl(int $codepoint)

Determines whether the specified code point is a control character.

A control character is one of the following: ISO 8-bit control character (U+0000..U+001f and U+007f..U+009f), `IntlChar::CHAR_CATEGORY_CONTROL_CHAR` (Cc), `IntlChar::CHAR_CATEGORY_FORMAT_CHAR` (Cf), `IntlChar::CHAR_CATEGORY_LINE_SEPARATOR` (Zl), `IntlChar::CHAR_CATEGORY_PARAGRAPH_SEPARATOR` (Zp)

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a control character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::iscntrl("A"));
var_dump(IntlChar::iscntrl(" "));
var_dump(IntlChar::iscntrl("\n"));
var_dump(IntlChar::iscntrl("\u{200e}"));
?>

   
```

        
    bool(false)
    bool(false)
    bool(true)
    bool(true)

       

</div>

# See Also

`IntlChar::isprint`, `IntlChar::PROPERTY_DEFAULT_IGNORABLE_CODE_POINT`, `ctype_cntrl`
