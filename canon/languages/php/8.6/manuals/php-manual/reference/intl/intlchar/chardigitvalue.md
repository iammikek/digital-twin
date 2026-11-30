<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar/chardigitvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlChar::charDigitValue

Get the decimal digit value of a decimal digit character

# Description

    int IntlChar::charDigitValue(int $codepoint)

Returns the decimal digit value of a decimal digit character.

Such characters have the general category "Nd" (decimal digit numbers) and a Numeric_Type of Decimal.

# Parameters

`codepoint`  

# Return Values

The decimal digit value of `codepoint`, or `-1` if it is not a decimal digit character. Returns `null` on failure.

# Examples

<div class="example">

<div class="title">

</div>

```
    
<?php
var_dump(IntlChar::charDigitValue("1"));
var_dump(IntlChar::charDigitValue("\u{0662}"));
var_dump(IntlChar::charDigitValue("\u{0E53}"));
?>

   
```

        
    int(1)
    int(2)
    int(3)

       

</div>

# See Also

`IntlChar::getNumericValue`
