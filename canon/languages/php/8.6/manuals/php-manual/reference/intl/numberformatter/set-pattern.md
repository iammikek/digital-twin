<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/set-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::setPattern

numfmt_set_pattern

Set formatter pattern

# Description

    bool NumberFormatter::setPattern(string $pattern)

    bool numfmt_set_pattern(NumberFormatter $formatter, string $pattern)

Set the pattern used by the formatter. Can not be used on a rule-based formatter.

# Parameters

`formatter`  
`NumberFormatter` object.

`pattern`  
Pattern in syntax described in [ICU DecimalFormat documentation](https://unicode-org.github.io/icu-docs/apidoc/released/icu4c/classDecimalFormat.html).

# Return Values

# Examples

<div class="example">

<div class="title">

`numfmt_set_pattern` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
echo "Pattern: ".numfmt_get_pattern($fmt)."\n";
echo numfmt_format($fmt, 1234567.891234567890000)."\n";
numfmt_set_pattern($fmt, "#0.# kg");
echo "Pattern: ".numfmt_get_pattern($fmt)."\n";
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
echo "Pattern: ".$fmt->getPattern()."\n";
echo $fmt->format(1234567.891234567890000)."\n";
$fmt->setPattern("#0.# kg");
echo "Pattern: ".$fmt->getPattern()."\n";
echo $fmt->format(1234567.891234567890000)."\n";
?>

   
```

</div>

    Pattern: #,##0.###
    1.234.567,891
    Pattern: #0.# kg
    1234567,9 kg

      

# See Also

`numfmt_get_error_code`, `numfmt_create`, `numfmt_get_pattern`
