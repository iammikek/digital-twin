<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/ord.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::ord

Return Unicode code point value of character

# Description

    int IntlChar::ord(int $character)

Returns the Unicode code point value of the given character.

This function complements `IntlChar::chr`.

# Parameters

`character`  

# Return Values

Returns the Unicode code point value as an integer.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::ord("A"));
var_dump(IntlChar::ord(" "));
var_dump(IntlChar::ord("\u{2603}"));
?>

   
```

        
    int(65)
    int(32)
    int(9731)

       

</div>

# See Also

`IntlChar::chr`, `mb_ord`, `ord`
