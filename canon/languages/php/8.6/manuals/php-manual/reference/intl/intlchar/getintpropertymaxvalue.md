<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getintpropertymaxvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getIntPropertyMaxValue

Get the max value for a Unicode property

# Description

    int IntlChar::getIntPropertyMaxValue(int $property)

Gets the maximum value for an enumerated/integer/binary Unicode property.

# Parameters

`property`  

# Return Values

The maximum value returned by `IntlChar::getIntPropertyValue` for a Unicode property. `<=0` if the property selector is out of range.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getIntPropertyMaxValue(IntlChar::PROPERTY_BIDI_CLASS));
var_dump(IntlChar::getIntPropertyMaxValue(IntlChar::PROPERTY_SCRIPT));
var_dump(IntlChar::getIntPropertyMaxValue(IntlChar::PROPERTY_IDEOGRAPHIC));
var_dump(IntlChar::getIntPropertyMaxValue(999999999)); // Some made-up value
?>

   
```

        
    int(22)
    int(166)
    int(1)
    int(-1)

       

</div>

# See Also

`IntlChar::hasBinaryProperty`, `IntlChar::getIntPropertyMinValue`, `IntlChar::getIntPropertyValue`, `IntlChar::getUnicodeVersion`
