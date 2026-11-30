<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/parse-currency.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::parseCurrency

numfmt_parse_currency

Parse a currency number

# Description

    float NumberFormatter::parseCurrency(string $string, string $currency, [int $offset = null])

    float numfmt_parse_currency(NumberFormatter $formatter, string $string, string $currency, [int $offset = null])

Parse a string into a float and a currency using the current formatter.

# Parameters

`formatter`  
`NumberFormatter` object.

`currency`  
Parameter to receive the currency name (3-letter ISO 4217 currency code).

`offset`  
Offset in the string at which to begin parsing. On return, this value will hold the offset at which parsing ended.

# Return Values

The parsed numeric value or `false` on error.

# Examples

<div class="example">

<div class="title">

`numfmt_parse_currency` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::CURRENCY );
$num = "1.234.567,89\xc2\xa0$";
echo "We have ".numfmt_parse_currency($fmt, $num, $curr)." in $curr\n";
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$fmt = new NumberFormatter( 'de_DE', NumberFormatter::CURRENCY );
$num = "1.234.567,89\xc2\xa0$";
echo "We have ".$fmt->parseCurrency($num, $curr)." in $curr\n";
?>

   
```

</div>

    We have 1234567.89 in USD

      

# See Also

`numfmt_get_error_code`, `numfmt_parse`, `numfmt_format_currency`
