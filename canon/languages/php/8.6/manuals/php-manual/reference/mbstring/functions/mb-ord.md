<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ord.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ord

Get Unicode code point of character

# Description

    int mb_ord(string $string, [string $encoding = null])

Returns the Unicode code point value of the given character.

This function complements `mb_chr`.

# Parameters

`string`  
A string

`encoding`  

# Return Values

The Unicode code point for the first character of `string` .

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

A basic `mb_ord` example

</div>

```
<?php
var_dump(mb_ord("A", "UTF-8"));
var_dump(mb_ord("🐘", "UTF-8"));
var_dump(mb_ord("\x80", "ISO-8859-1"));
var_dump(mb_ord("\x80", "Windows-1252"));
?>

    
```

    int(65)
    int(128024)
    int(128)
    int(8364)
        

</div>

# See Also

`mb_internal_encoding`, `mb_chr`, `IntlChar::ord`, `ord`
