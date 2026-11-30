<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isidstart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isIDStart

Check if code point is permissible as the first character in an identifier

# Description

    bool IntlChar::isIDStart(int $codepoint)

Determines if the specified character is permissible as the first character in an identifier according to Unicode (The Unicode Standard, Version 3.0, chapter 5.16 Identifiers).

`true` for characters with general categories "L" (letters) and "Nl" (letter numbers).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` may start an identifier, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isIDStart("A"));
var_dump(IntlChar::isIDStart("$"));
var_dump(IntlChar::isIDStart("\n"));
var_dump(IntlChar::isIDStart("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isalpha`, `IntlChar::isIDPart`, `IntlChar::PROPERTY_ID_START`
