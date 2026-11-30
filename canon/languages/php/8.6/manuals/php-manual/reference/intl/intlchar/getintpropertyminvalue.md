<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getintpropertyminvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getIntPropertyMinValue

Get the min value for a Unicode property

# Description

    int IntlChar::getIntPropertyMinValue(int $property)

Gets the minimum value for an enumerated/integer/binary Unicode property.

# Parameters

`property`  

# Return Values

The minimum value returned by `IntlChar::getIntPropertyValue` for a Unicode property. `0` if the property selector is out of range.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getIntPropertyMinValue(IntlChar::PROPERTY_BIDI_CLASS));
var_dump(IntlChar::getIntPropertyMinValue(IntlChar::PROPERTY_SCRIPT));
var_dump(IntlChar::getIntPropertyMinValue(IntlChar::PROPERTY_IDEOGRAPHIC));
var_dump(IntlChar::getIntPropertyMinValue(999999999)); // Some made-up value
?>

   
```

        
    int(0)
    int(0)
    int(0)
    int(0)

       

</div>

# See Also

`IntlChar::hasBinaryProperty`, `IntlChar::getIntPropertyMaxValue`, `IntlChar::getIntPropertyValue`, `IntlChar::getUnicodeVersion`
