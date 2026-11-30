<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isalpha.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isalpha

Check if code point is a letter character

# Description

    bool IntlChar::isalpha(int $codepoint)

Determines whether the specified code point is a letter character. `true` for general categories "L" (letters).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a letter character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isalpha("A"));
var_dump(IntlChar::isalpha("1"));
var_dump(IntlChar::isalpha("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isalnum`, `IntlChar::isdigit`, `ctype_alpha`
