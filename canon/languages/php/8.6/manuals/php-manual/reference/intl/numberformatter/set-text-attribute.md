<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/set-text-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::setTextAttribute

numfmt_set_text_attribute

Set a text attribute

# Description

    bool NumberFormatter::setTextAttribute(int $attribute, string $value)

    bool numfmt_set_text_attribute(NumberFormatter $formatter, int $attribute, string $value)

Set a text attribute associated with the formatter. An example of a text attribute is the suffix for positive numbers. If the formatter does not understand the attribute, `U_UNSUPPORTED_ERROR` error is produced. Rule-based formatters only understand `NumberFormatter::DEFAULT_RULESET` and `NumberFormatter::PUBLIC_RULESETS`.

# Parameters

`formatter`  
`NumberFormatter` object.

`attribute`  
Attribute specifier - one of the [text attribute](#intl.numberformatter-constants.unumberformattextattribute) constants.

`value`  
Text for the attribute value.

# Return Values

# Examples

<div class="example">

<div class="title">

`numfmt_set_text_attribute` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
echo "Prefix: ".numfmt_get_text_attribute($fmt, NumberFormatter::NEGATIVE_PREFIX)."\n";
echo numfmt_format($fmt, -1234567.891234567890000)."\n";
numfmt_set_text_attribute($fmt, NumberFormatter::NEGATIVE_PREFIX, "MINUS");
echo "Prefix: ".numfmt_get_text_attribute($fmt, NumberFormatter::NEGATIVE_PREFIX)."\n";
echo numfmt_format($fmt, -1234567.891234567890000)."\n";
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
echo "Prefix: ".$fmt->getTextAttribute(NumberFormatter::NEGATIVE_PREFIX)."\n";
echo $fmt->format(-1234567.891234567890000)."\n";
$fmt->setTextAttribute(NumberFormatter::NEGATIVE_PREFIX, "MINUS");
echo "Prefix: ".$fmt->getTextAttribute(NumberFormatter::NEGATIVE_PREFIX)."\n";
echo $fmt->format(-1234567.891234567890000)."\n";
?>

   
```

</div>

    Prefix: -
    -1.234.567,891
    Prefix: MINUS
    MINUS1.234.567,891

      

# See Also

`numfmt_get_error_code`, `numfmt_get_text_attribute`, `numfmt_set_attribute`
