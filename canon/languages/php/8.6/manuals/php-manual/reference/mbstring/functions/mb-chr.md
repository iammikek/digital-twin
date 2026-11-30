<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-chr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_chr

Return character by Unicode code point value

# Description

    string mb_chr(int $codepoint, [string $encoding = null])

Returns a string containing the character specified by the Unicode code point value, encoded in the specified encoding.

This function complements `mb_ord`.

# Parameters

`codepoint`  
A Unicode codepoint value, e.g. `128024` for *U+1F418 ELEPHANT*

`encoding`  

# Return Values

A string containing the requested character, if it can be represented in the specified encoding .

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
$values = [65, 63, 0x20AC, 128024];
foreach ($values as $value) {
    var_dump(mb_chr($value, 'UTF-8'));
    var_dump(mb_chr($value, 'ISO-8859-1'));
}
?>

   
```

        
    string(1) "A"
    string(1) "A"
    string(1) "?"
    string(1) "?"
    string(3) "€"
    bool(false)
    string(4) "🐘"
    bool(false)

       

</div>

# See Also

`mb_internal_encoding`, `mb_ord`, `IntlChar::ord`, `chr`
