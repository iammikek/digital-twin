<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/isjavaidpart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::isJavaIDPart

Check if code point is permissible in a Java identifier

# Description

    bool IntlChar::isJavaIDPart(int $codepoint)

Determines if the specified character is permissible in a Java identifier.

In addition to `IntlChar::isIDPart`, `true` for characters with general category "Sc" (currency symbols).

# Parameters

`codepoint`  

# Return Values

Returns `true` if `codepoint` may occur in a Java identifier, `false` if not. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::isJavaIDPart("A"));
var_dump(IntlChar::isJavaIDPart("$"));
var_dump(IntlChar::isJavaIDPart("\n"));
var_dump(IntlChar::isJavaIDPart("\u{2603}"));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

`IntlChar::isIDIgnorable`, `IntlChar::isIDPart`, `IntlChar::isJavaIDStart`, `IntlChar::isalpha`, `IntlChar::isdigit`
