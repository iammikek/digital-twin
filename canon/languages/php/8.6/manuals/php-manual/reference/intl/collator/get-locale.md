<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/get-locale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::getLocale

collator_get_locale

Get the locale name of the collator

# Description

    string Collator::getLocale(int $type)

    string collator_get_locale(Collator $object, int $type)

Get collector locale name.

# Parameters

`object`  
`Collator` object.

`type`  
You can choose between valid and actual locale ( `Locale::VALID_LOCALE` and `Locale::ACTUAL_LOCALE`, respectively).

# Return Values

Real locale name from which the collation data comes. If the collator was instantiated from rules or an error occurred, returns `false`.

# Examples

<div class="example">

<div class="title">

`collator_get_locale` example

</div>

```
<?php
$coll    = collator_create( 'en_US_California' );
$res_val = collator_get_locale( $coll, Locale::VALID_LOCALE );
$res_act = collator_get_locale( $coll, Locale::ACTUAL_LOCALE );
printf( "Valid locale name: %s\nActual locale name: %s\n",
         $res_val, $res_act );
?>

    
```

    Requested locale name: en_US_California
    Valid locale name: en_US
    Actual locale name: en

        

</div>

# See Also

`collator_create`
