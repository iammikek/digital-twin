<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/parse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::parse

numfmt_parse

Parse a number

# Description

    int NumberFormatter::parse(string $string, [int $type = NumberFormatter::TYPE_DOUBLE], [int $offset = null])

    int numfmt_parse(NumberFormatter $formatter, string $string, [int $type = NumberFormatter::TYPE_DOUBLE], [int $offset = null])

Parse a string into a number using the current formatter rules.

# Parameters

`formatter`  
`NumberFormatter` object.

`string`  
The string to parse for the number.

`type`  
The [ formatting type](#intl.numberformatter-constants.types) to use. By default, `NumberFormatter::TYPE_DOUBLE` is used. Note that `NumberFormatter::TYPE_CURRENCY` is not supported; use NumberFormatter::parseCurrency instead.

`offset`  
Offset in the string at which to begin parsing. On return, this value will hold the offset at which parsing ended.

# Return Values

The value of the parsed number or `false` on error.

# Examples

<div class="example">

<div class="title">

`numfmt_parse` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
$num = "1.234.567,891";
echo numfmt_parse($fmt, $num)."\n";
echo numfmt_parse($fmt, $num, NumberFormatter::TYPE_INT32)."\n";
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
$num = "1.234.567,891";
echo $fmt->parse($num)."\n";
echo $fmt->parse($num, NumberFormatter::TYPE_INT32)."\n";
?>

   
```

</div>

    1234567.891
    1234567

      

# See Also

`numfmt_get_error_code`, `numfmt_format`, `numfmt_parse_currency`
