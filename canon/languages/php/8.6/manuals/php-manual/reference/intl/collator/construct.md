<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::\_\_construct

Create a collator

# Description

<div data-wrapper="1" role="Collator">

public

</div>

<div data-wrapper="1" role="Collator">

Collator::\_\_construct

</div>

<div data-wrapper="1" role="Collator">

string

</div>

<div data-wrapper="1" role="Collator">

locale

</div>

Creates a new instance of `Collator`.

# Parameters

`locale`  
The locale whose collation rules should be used. Special values for locales can be passed in - if an empty `string` is passed for the locale, the default locale's collation rules will be used. If `"root"` is passed, [UCA](https://www.unicode.org/reports/tr10/) rules will be used.

The `locale` attribute is typically the most important attribute for correct sorting and matching, according to the user expectations in different countries and regions. The default [UCA](https://www.unicode.org/reports/tr10/) ordering will only sort a few languages such as Dutch and Portuguese correctly ("correctly" meaning according to the normal expectations for users of the languages). Otherwise, you need to supply the locale to UCA in order to properly collate text for a given language. Thus a locale needs to be supplied so as to choose a collator that is correctly tailored for that locale. The choice of a locale will automatically preset the values for all of the attributes to something that is reasonable for that locale. Thus most of the time the other attributes do not need to be explicitly set. In some cases, the choice of locale will make a difference in string comparison performance and/or sort key length.

# Errors/Exceptions

Returns an "empty" object on error. Use `intl_get_error_code` and/or `intl_get_error_message` to know what happened.

# Examples

<div class="example">

<div class="title">

`Collator::__construct` example

</div>

```
<?php
$coll = new Collator('en_CA');
?>

    
```

</div>

# See Also

`Collator::create`, `collator_create`
