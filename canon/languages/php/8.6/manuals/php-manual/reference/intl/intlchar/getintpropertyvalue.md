<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getintpropertyvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getIntPropertyValue

Get the value for a Unicode property for a code point

# Description

    int IntlChar::getIntPropertyValue(int $codepoint, int $property)

Gets the property value for an enumerated or integer Unicode property for a code point. Also returns binary and mask property values.

# Parameters

`codepoint`  

`property`  

# Return Values

Returns the numeric value that is directly the property value or, for enumerated properties, corresponds to the numeric value of the enumerated constant of the respective property value enumeration type. Returns `null` on failure.

Returns `0` or `1` (for `false`/`true`) for binary Unicode properties.

Returns a bit-mask for mask properties.

Returns `0` if `property` is out of bounds or if the Unicode version does not have data for the property at all, or not for this code point.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getIntPropertyValue("A", IntlChar::PROPERTY_ALPHABETIC) === 1);
var_dump(IntlChar::getIntPropertyValue("[", IntlChar::PROPERTY_BIDI_MIRRORED) === 1);
var_dump(IntlChar::getIntPropertyValue("Φ", IntlChar::PROPERTY_BLOCK) === IntlChar::BLOCK_CODE_GREEK);
?>

   
```

        
    bool(true)
    bool(true)
    bool(true)

       

</div>

# See Also

`IntlChar::hasBinaryProperty`, `IntlChar::getIntPropertyMinValue`, `IntlChar::getIntPropertyMaxValue`, `IntlChar::getUnicodeVersion`
