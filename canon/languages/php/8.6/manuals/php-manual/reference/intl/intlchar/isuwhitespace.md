<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isuwhitespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isUWhiteSpace

Check if code point has the White_Space Unicode property

# Description

    bool IntlChar::isUWhiteSpace(int $codepoint)

Check if a code point has the White_Space Unicode property.

This is the same as `IntlChar::hasBinaryProperty($codepoint, IntlChar::PROPERTY_WHITE_SPACE)`

> [!NOTE]
> This is different from both `IntlChar::isspace` and `IntlChar::isWhitespace`.

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` has the White_Space Unicode property, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isUWhiteSpace("A"));
var_dump(IntlChar::isUWhiteSpace(" "));
var_dump(IntlChar::isUWhiteSpace("\n"));
var_dump(IntlChar::isUWhiteSpace("\t"));
var_dump(IntlChar::isUWhiteSpace("\u{00A0}"));
?>

   
```

        
    bool(false)
    bool(true)
    bool(true)
    bool(true)
    bool(true)

       

</div>

# See Also

`IntlChar::isspace`, `IntlChar::isWhitespace`, `IntlChar::isJavaSpaceChar`, `IntlChar::hasBinaryProperty`, `IntlChar::PROPERTY_WHITE_SPACE`
