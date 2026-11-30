<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isalnum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isalnum

Check if code point is an alphanumeric character

# Description

    bool IntlChar::isalnum(int $codepoint)

Determines whether the specified code point is an alphanumeric character (letter or digit). `true` for characters with general categories "L" (letters) and "Nd" (decimal digit numbers).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is an alphanumeric character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isalnum("A"));
var_dump(IntlChar::isalnum("1"));
var_dump(IntlChar::isalnum("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)

       

</div>

# See Also

`IntlChar::isalpha`, `IntlChar::isdigit`, `ctype_alnum`
