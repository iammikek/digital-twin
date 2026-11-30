<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/get-symbol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::getSymbol

numfmt_get_symbol

Get a symbol value

# Description

    string NumberFormatter::getSymbol(int $symbol)

    string numfmt_get_symbol(NumberFormatter $formatter, int $symbol)

Get a symbol associated with the formatter. The formatter uses symbols to represent the special locale-dependent characters in a number, for example the percent sign. This API is not supported for rule-based formatters.

# Parameters

`formatter`  
`NumberFormatter` object.

`symbol`  
Symbol specifier, one of the [ format symbol](#intl.numberformatter-constants.unumberformatsymbol) constants.

# Return Values

The symbol string or `false` on error.

# Examples

<div class="example">

<div class="title">

`numfmt_get_symbol` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
echo "Sep: ".numfmt_get_symbol($fmt, NumberFormatter::GROUPING_SEPARATOR_SYMBOL)."\n";
echo numfmt_format($fmt, 1234567.891234567890000)."\n";
numfmt_set_symbol($fmt, NumberFormatter::GROUPING_SEPARATOR_SYMBOL, "*");
echo "Sep: ".numfmt_get_symbol($fmt, NumberFormatter::GROUPING_SEPARATOR_SYMBOL)."\n";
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
echo "Sep: ".$fmt->getSymbol(NumberFormatter::GROUPING_SEPARATOR_SYMBOL)."\n";
echo $fmt->format(1234567.891234567890000)."\n";
$fmt->setSymbol(NumberFormatter::GROUPING_SEPARATOR_SYMBOL, "*");
echo "Sep: ".$fmt->getSymbol(NumberFormatter::GROUPING_SEPARATOR_SYMBOL)."\n";
echo $fmt->format(1234567.891234567890000)."\n";
?>

   
```

</div>

    Sep: .
    1.234.567,891
    Sep: *
    1*234*567,891

      

# See Also

`numfmt_get_error_code`, `numfmt_set_symbol`
