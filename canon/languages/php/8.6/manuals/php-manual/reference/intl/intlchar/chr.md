<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/chr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::chr

Return Unicode character by code point value

# Description

    string IntlChar::chr(int $codepoint)

Returns a string containing the character specified by the Unicode code point value.

This method complements IntlChar::ord.

# Parameters

`codepoint`  

# Return Values

A string containing the single character specified by the Unicode code point value, or `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
$values = ["A", 63, 123, 9731];
foreach ($values as $value) {
    var_dump(IntlChar::chr($value));
}
?>

   
```

        
    string(1) "A"
    string(1) "?"
    string(1) "{"
    string(3) "☃"

       

</div>

# See Also

`IntlChar::ord`, `mb_chr`, `chr`
