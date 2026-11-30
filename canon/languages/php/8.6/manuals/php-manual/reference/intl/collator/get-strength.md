<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/get-strength.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::getStrength

collator_get_strength

Get current collation strength

# Description

    int Collator::getStrength()

    int collator_get_strength(Collator $object)

# Parameters

`object`  
`Collator` object.

# Return Values

Returns current collation strength,.

# Examples

<div class="example">

<div class="title">

`collator_get_strength` example

</div>

```
<?php
$coll     = collator_create( 'en_US' );
$strength = collator_get_strength( $coll );
?>

    
```

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_set_strength`, `collator_get_attribute`
