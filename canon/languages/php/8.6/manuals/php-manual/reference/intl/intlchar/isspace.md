<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isspace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isspace

Check if code point is a space character

# Description

    bool IntlChar::isspace(int $codepoint)

Determines if the specified character is a space character or not.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` is a space character, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isspace("A"));
var_dump(IntlChar::isspace(" "));
var_dump(IntlChar::isspace("\n"));
var_dump(IntlChar::isspace("\t"));
var_dump(IntlChar::isspace("\u{00A0}"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(true)
    bool(true)
    bool(true)

       

</div>

# See Also

`IntlChar::isJavaSpaceChar`, `IntlChar::isWhitespace`, `IntlChar::isUWhiteSpace`, `ctype_space`
