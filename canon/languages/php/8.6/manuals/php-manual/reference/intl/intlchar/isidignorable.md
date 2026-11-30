<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isidignorable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isIDIgnorable

Check if code point is an ignorable character

# Description

    bool IntlChar::isIDIgnorable(int $codepoint)

Determines if the specified character should be regarded as an ignorable character in an identifier.

`true` for characters with general category "Cf" (format controls) as well as non-whitespace ISO controls (U+0000..U+0008, U+000E..U+001B, U+007F..U+009F).

> [!NOTE]
> Note that Unicode just recommends to ignore Cf (format controls).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is ignorable in identifiers, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isIDIgnorable("A"));
var_dump(IntlChar::isIDIgnorable(" "));
var_dump(IntlChar::isIDIgnorable("\u{007F}"));
?>

   
```

        
    bool(false)
    bool(false)
    bool(true)

       

</div>

# See Also

`IntlChar::isIDStart`, `IntlChar::isIDPart`, `IntlChar::PROPERTY_DEFAULT_IGNORABLE_CODE_POINT`
