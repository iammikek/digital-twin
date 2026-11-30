<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/get-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::getAttribute

collator_get_attribute

Get collation attribute value

# Description

    int Collator::getAttribute(int $attribute)

    int collator_get_attribute(Collator $object, int $attribute)

Get a value of an integer collator attribute.

# Parameters

`object`  
`Collator` object.

`attribute`  
Attribute to get value for.

# Return Values

Attribute value,.

# Examples

<div class="example">

<div class="title">

`collator_get_attribute` example

</div>

```
<?php
$coll = collator_create( 'en_CA' );
$val = collator_get_attribute( $coll, Collator::NUMERIC_COLLATION );
if( $val === false )
{
    // Handle error.
}
?>

    
```

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_set_attribute`, `collator_get_strength`
