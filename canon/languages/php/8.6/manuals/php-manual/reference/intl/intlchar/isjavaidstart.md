<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isjavaidstart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isJavaIDStart

Check if code point is permissible as the first character in a Java identifier

# Description

    bool IntlChar::isJavaIDStart(int $codepoint)

Determines if the specified character is permissible as the start of a Java identifier.

In addition to `IntlChar::isIDStart`, `true` for characters with general categories "Sc" (currency symbols) and "Pc" (connecting punctuation).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` may start a Java identifier, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isJavaIDStart("A"));
var_dump(IntlChar::isJavaIDStart("$"));
var_dump(IntlChar::isJavaIDStart("\n"));
var_dump(IntlChar::isJavaIDStart("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isIDStart`, `IntlChar::isJavaIDPart`, `IntlChar::isalpha`
