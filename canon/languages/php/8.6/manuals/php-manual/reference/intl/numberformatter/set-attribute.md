<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/set-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::setAttribute

numfmt_set_attribute

Set an attribute

# Description

    bool NumberFormatter::setAttribute(int $attribute, int $value)

    bool numfmt_set_attribute(NumberFormatter $formatter, int $attribute, int $value)

Set a numeric attribute associated with the formatter. An example of a numeric attribute is the number of integer digits the formatter will produce.

# Parameters

`formatter`  
`NumberFormatter` object.

`attribute`  
Attribute specifier - one of the [ numeric attribute](#intl.numberformatter-constants.unumberformatattribute) constants.

`value`  
The attribute value.

# Return Values

# Examples

<div class="example">

<div class="title">

`numfmt_set_attribute` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
echo "Digits: ".numfmt_get_attribute($fmt, NumberFormatter::MAX_FRACTION_DIGITS)."\n";
echo numfmt_format($fmt, 1234567.891234567890000)."\n";
numfmt_set_attribute($fmt, NumberFormatter::MAX_FRACTION_DIGITS, 2);
echo "Digits: ".numfmt_get_attribute($fmt, NumberFormatter::MAX_FRACTION_DIGITS)."\n";
echo numfmt_format($fmt, 1234567.891234567890000)."\n";
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new NumberFormatter( 'de_DE', NumberFormatter::DECIMAL );
echo "Digits: ".$fmt->getAttribute(NumberFormatter::MAX_FRACTION_DIGITS)."\n";
echo $fmt->format(1234567.891234567890000)."\n";
$fmt->setAttribute(NumberFormatter::MAX_FRACTION_DIGITS, 2);
echo "Digits: ".$fmt->getAttribute(NumberFormatter::MAX_FRACTION_DIGITS)."\n";
echo $fmt->format(1234567.891234567890000)."\n";
?>

   
```

</div>

    Digits: 3
    1.234.567,891
    Digits: 2
    1.234.567,89

      

<div class="example">

<div class="title">

Using `NumberFormatter::ROUNDING_MODE` to truncate values

</div>

By default, `NumberFormatter` rounds values. Using `NumberFormatter::ROUND_DOWN` as the `NumberFormatter::ROUNDING_MODE` truncates the value to the specified number of fraction digits without rounding.

```
<?php
$fmt = new NumberFormatter('en_US', NumberFormatter::DECIMAL);
$fmt->setAttribute(NumberFormatter::FRACTION_DIGITS, 2);

echo "Default rounding mode:\n";
echo $fmt->format(3.789), "\n"; // 3.79 (rounded up)
echo $fmt->format(3.781), "\n"; // 3.78 (rounded down)

$fmt->setAttribute(NumberFormatter::ROUNDING_MODE, NumberFormatter::ROUND_DOWN);

echo "\nWith ROUND_DOWN (truncate):\n";
echo $fmt->format(3.789), "\n"; // 3.78 (truncated)
echo $fmt->format(3.781), "\n"; // 3.78 (truncated)
?>

   
```

    Default rounding mode:
    3.79
    3.78

    With ROUND_DOWN (truncate):
    3.78
    3.78

       

</div>

# See Also

`numfmt_get_error_code`, `numfmt_get_attribute`, `numfmt_set_text_attribute`
