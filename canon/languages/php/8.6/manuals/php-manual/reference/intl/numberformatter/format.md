<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/format.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::format

numfmt_format

Format a number

# Description

    string NumberFormatter::format(int $num, [int $type = NumberFormatter::TYPE_DEFAULT])

    string numfmt_format(NumberFormatter $formatter, int $num, [int $type = NumberFormatter::TYPE_DEFAULT])

Format a numeric value according to the formatter rules.

# Parameters

`formatter`  
`NumberFormatter` object.

`num`  
The value to format. Can be `int` or `float`, other values will be converted to a numeric value.

`type`  
The [ formatting type](#intl.numberformatter-constants.types) to use. Note that `NumberFormatter::TYPE_CURRENCY` is not supported; use NumberFormatter::formatCurrency instead.

# Return Values

Returns the string containing formatted value, or `false` on error.

# Examples

<div class="example">

<div class="title">

`numfmt_format` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
$data = numfmt_format($fmt, 1234567.891234567890000);
var_dump($data);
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
$data = $fmt->format(1234567.891234567890000);
var_dump($data);
?>

   
```

</div>

    string(13) "1.234.567,891"

      

# Notes

> [!NOTE]
> Formats achievable by this method of formatting cannot fully use the possibilities of underlying ICU library, such as to format currency with narrow currency symbol.
>
> To fully utilize them use `msgfmt_format_message`.

# See Also

`numfmt_get_error_code`, `numfmt_format_currency`, `numfmt_parse`, `msgfmt_format_message`
