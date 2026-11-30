<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/set-symbol.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::setSymbol

numfmt_set_symbol

Set a symbol value

# Description

    bool NumberFormatter::setSymbol(int $symbol, string $value)

    bool numfmt_set_symbol(NumberFormatter $formatter, int $symbol, string $value)

Set a symbol associated with the formatter. The formatter uses symbols to represent the special locale-dependent characters in a number, for example the percent sign. This API is not supported for rule-based formatters.

# Parameters

`formatter`  
`NumberFormatter` object.

`symbol`  
Symbol specifier, one of the [ format symbol](#intl.numberformatter-constants.unumberformatsymbol) constants.

`value`  
Text for the symbol.

# Return Values

# Examples

<div class="example">

<div class="title">

`numfmt_set_symbol` example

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

`numfmt_get_error_code`, `numfmt_get_symbol`
