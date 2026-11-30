<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/get-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::getAttribute

numfmt_get_attribute

Get an attribute

# Description

    int NumberFormatter::getAttribute(int $attribute)

    int numfmt_get_attribute(NumberFormatter $formatter, int $attribute)

Get a numeric attribute associated with the formatter. An example of a numeric attribute is the number of integer digits the formatter will produce.

# Parameters

`formatter`  
`NumberFormatter` object.

`attribute`  
Attribute specifier - one of the [ numeric attribute](#intl.numberformatter-constants.unumberformatattribute) constants.

# Return Values

Return attribute value on success, or `false` on error.

# Examples

<div class="example">

<div class="title">

`numfmt_get_attribute` example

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

      

# See Also

`numfmt_get_error_code`, `numfmt_get_text_attribute`, `numfmt_set_attribute`
