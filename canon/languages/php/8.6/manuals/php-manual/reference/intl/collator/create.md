<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::create

collator_create

Create a collator

# Description

    Collator Collator::create(string $locale)

    Collator collator_create(string $locale)

The strings will be compared using the options already specified.

# Parameters

`locale`  
The locale containing the required collation rules. Special values for locales can be passed in - if an empty `string` is passed for the locale, the default locale collation rules will be used. If `"root"` is passed, [UCA](https://www.unicode.org/reports/tr10/) rules will be used.

# Return Values

Return new instance of `Collator` object, or `null` on error.

# Examples

<div class="example">

<div class="title">

`collator_create` example

</div>

```
<?php
$coll = collator_create( 'en_US' );

if( !isset( $coll ) ) {
    printf( "Collator creation failed: %s\n", intl_get_error_message() );
    exit( 1 );
}
?>

    
```

</div>

# See Also

`Collator::__construct`
