<!-- Source: PHP Documentation, php/doc-en, reference/intl/numberformatter/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

NumberFormatter::create

numfmt_create

NumberFormatter::\_\_construct

Create a number formatter

# Description

(method)

    NumberFormatter NumberFormatter::create(string $locale, int $style, [string $pattern = null])

    NumberFormatter numfmt_create(string $locale, int $style, [string $pattern = null])

(constructor):

<div data-wrapper="1" role="NumberFormatter">

public

</div>

<div data-wrapper="1" role="NumberFormatter">

NumberFormatter::\_\_construct

</div>

<div data-wrapper="1" role="NumberFormatter">

string

</div>

<div data-wrapper="1" role="NumberFormatter">

locale

</div>

<div data-wrapper="1" role="NumberFormatter">

int

</div>

<div data-wrapper="1" role="NumberFormatter">

style

</div>

<div data-wrapper="1" role="NumberFormatter">

string

</div>

<div data-wrapper="1" role="NumberFormatter">

null

</div>

<div data-wrapper="1" role="NumberFormatter">

pattern

</div>

<div data-wrapper="1" role="NumberFormatter">

null

</div>

Creates a number formatter.

# Parameters

`locale`  
Locale in which the number would be formatted (locale name, e.g. en_CA).

`style`  
Style of the formatting, one of the [ format style](#intl.numberformatter-constants.unumberformatstyle) constants. If `NumberFormatter::PATTERN_DECIMAL` or `NumberFormatter::PATTERN_RULEBASED` is passed then the number format is opened using the given pattern, which must conform to the syntax described in [ICU DecimalFormat documentation](https://unicode-org.github.io/icu-docs/apidoc/released/icu4c/classDecimalFormat.html) or [ICU RuleBasedNumberFormat documentation](https://unicode-org.github.io/icu/userguide/format_parse/numbers/rbnf.html), respectively.

`pattern`  
Pattern string if the chosen style requires a pattern.

# Return Values

Returns `NumberFormatter` object or `null` on error.

# Errors/Exceptions

A ValueError is thrown if `locale` is invalid.

# Changelog

| Version | Description                                    |
|---------|------------------------------------------------|
| 8.4.0   | A ValueError is thrown if `locale` is invalid. |
| 8.0.0   | `pattern` is nullable now.                     |

# Examples

<div class="example">

<div class="title">

`numfmt_create` example

</div>

```
<?php
$fmt = numfmt_create( 'de_DE', NumberFormatter::DECIMAL );
echo numfmt_format($fmt, 1234567.891234567890000)."\n";
$fmt = numfmt_create( 'it', NumberFormatter::SPELLOUT );
echo numfmt_format($fmt, 1142)."\n";
?>

   
```

</div>

<div class="example">

<div class="title">

`NumberFormatter::create` example

</div>

```
<?php
$fmt = new NumberFormatter( 'de_DE', NumberFormatter::DECIMAL );
echo $fmt->format(1234567.891234567890000)."\n";
$fmt = new NumberFormatter( 'it', NumberFormatter::SPELLOUT );
echo $fmt->format(1142)."\n";
?>

   
```

</div>

    1.234.567,891
    millicentoquarantadue

      

# See Also

`numfmt_format`, `numfmt_parse`
