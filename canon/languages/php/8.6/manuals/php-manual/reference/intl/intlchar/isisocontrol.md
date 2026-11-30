<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isisocontrol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isISOControl

Check if code point is an ISO control code

# Description

    bool IntlChar::isISOControl(int $codepoint)

Determines whether the specified code point is an ISO control code.

`true` for U+0000..U+001f and U+007f..U+009f (general category "Cc").

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is an ISO control code, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isISOControl(" "));
var_dump(IntlChar::isISOControl("\n"));
var_dump(IntlChar::isISOControl("\u{200e}"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::iscntrl`
