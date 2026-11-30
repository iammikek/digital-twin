<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/format-currency.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::formatCurrency

numfmt_format_currency

Format a currency value

# Description

    string NumberFormatter::formatCurrency(float $amount, string $currency)

    string numfmt_format_currency(NumberFormatter $formatter, float $amount, string $currency)

Format the currency value according to the formatter rules.

# Parameters

`formatter`  
`NumberFormatter` object.

`amount`  
The numeric currency value.

`currency`  
The 3-letter ISO 4217 currency code indicating the currency to use.

# Return Values

String representing the formatted currency value, .

# Examples

<div class="example">

<div class="title">

`numfmt_format_currency` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::CURRENCY );
echo numfmt_format_currency($fmt, 1234567.891234567890000, "EUR")."\n";
echo numfmt_format_currency($fmt, 1234567.891234567890000, "RUR")."\n";
$fmt = numfmt_create( 'ru_RU', NumberFormatter::CURRENCY );
echo numfmt_format_currency($fmt, 1234567.891234567890000, "EUR")."\n";
echo numfmt_format_currency($fmt, 1234567.891234567890000, "RUR")."\n";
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
echo $fmt->formatCurrency(1234567.891234567890000, "EUR")."\n";
echo $fmt->formatCurrency(1234567.891234567890000, "RUR")."\n";
$fmt = new NumberFormatter( 'ru_RU', NumberFormatter::CURRENCY );
echo $fmt->formatCurrency(1234567.891234567890000, "EUR")."\n";
echo $fmt->formatCurrency(1234567.891234567890000, "RUR")."\n";
?>

   
```

</div>

    1.234.567,89 €
    1.234.567,89 RUR
    1 234 567,89€
    1 234 567,89р.

      

# Notes

> [!NOTE]
> Formats achievable by this method of formatting cannot fully use the possibilities of underlying ICU library, such as to format currency with narrow currency symbol.
>
> To fully utilize them use `msgfmt_format_message`.

# See Also

`numfmt_get_error_code`, `numfmt_format`, `numfmt_parse_currency`, `msgfmt_format_message`
