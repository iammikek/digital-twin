<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/get-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::getPattern

numfmt_get_pattern

Get formatter pattern

# Description

    string NumberFormatter::getPattern()

    string numfmt_get_pattern(NumberFormatter $formatter)

Extract pattern used by the formatter.

# Parameters

`formatter`  
`NumberFormatter` object.

# Return Values

Pattern `string` that is used by the formatter, or `false` if an error happens.

# Examples

<div class="example">

<div class="title">

`numfmt_get_pattern` example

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

`numfmt_get_error_code`, `numfmt_set_pattern`, `numfmt_create`
