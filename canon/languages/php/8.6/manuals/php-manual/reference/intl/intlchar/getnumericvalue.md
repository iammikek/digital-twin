<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/getnumericvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::getNumericValue

Get the numeric value for a Unicode code point

# Description

    float IntlChar::getNumericValue(int $codepoint)

Gets the numeric value for a Unicode code point as defined in the Unicode Character Database.

For characters without any numeric values in the Unicode Character Database, this function will return `IntlChar::NO_NUMERIC_VALUE`.

# Parameters

`codepoint`  

# Return Values

Numeric value of `codepoint`, or `IntlChar::NO_NUMERIC_VALUE` if none is defined. This constant was added in PHP 7.0.6, prior to this version the literal value (`float`)`-123456789` may be used instead. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::getNumericValue("4"));
var_dump(IntlChar::getNumericValue("x"));
var_dump(IntlChar::getNumericValue("\u{216C}"));
?>

   
```

        
    float(4)
    float(-123456789)
    float(50)

       

</div>
