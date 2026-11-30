<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isprint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isprint

Check if code point is a printable character

# Description

    bool IntlChar::isprint(int $codepoint)

Determines whether the specified code point is a printable character.

`true` for general categories other than "C" (controls).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a printable character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isprint("A"));
var_dump(IntlChar::isprint(" "));
var_dump(IntlChar::isprint("\n"));
var_dump(IntlChar::isprint("\u{200e}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::iscntrl`, `IntlChar::PROPERTY_DEFAULT_IGNORABLE_CODE_POINT`, `ctype_print`
