<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/hasbinaryproperty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::hasBinaryProperty

Check a binary Unicode property for a code point

# Description

    bool IntlChar::hasBinaryProperty(int $codepoint, int $property)

Checks a binary Unicode property for a code point.

Unicode, especially in version 3.2, defines many more properties than the original set in UnicodeData.txt.

The properties APIs are intended to reflect Unicode properties as defined in the Unicode Character Database (UCD) and Unicode Technical Reports (UTR). For details about the properties see <https://www.unicode.org/ucd/>. For names of Unicode properties see the UCD file PropertyAliases.txt.

# Parameters

`codepoint`  

`property`  

# Return Values

Returns `true` or `false` according to the binary Unicode property value for `codepoint`. Also `false` if `property` is out of bounds or if the Unicode version does not have data for the property at all, or not for this code point. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::hasBinaryProperty("A", IntlChar::PROPERTY_ALPHABETIC));
var_dump(IntlChar::hasBinaryProperty("A", IntlChar::PROPERTY_CASE_SENSITIVE));
var_dump(IntlChar::hasBinaryProperty("A", IntlChar::PROPERTY_BIDI_MIRRORED));
var_dump(IntlChar::hasBinaryProperty("[", IntlChar::PROPERTY_ALPHABETIC));
var_dump(IntlChar::hasBinaryProperty("[", IntlChar::PROPERTY_CASE_SENSITIVE));
var_dump(IntlChar::hasBinaryProperty("[", IntlChar::PROPERTY_BIDI_MIRRORED));
?>

   
```

        
    bool(true)
    bool(true)
    bool(false)
    bool(false)
    bool(false)
    bool(true)

       

</div>

# See Also

`IntlChar::getIntPropertyValue`, `IntlChar::getUnicodeVersion`
