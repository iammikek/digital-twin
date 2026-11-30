<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/set-attribute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::setAttribute

collator_set_attribute

Set collation attribute

# Description

    bool Collator::setAttribute(int $attribute, int $value)

    bool collator_set_attribute(Collator $object, int $attribute, int $value)

# Parameters

`object`  
`Collator` object.

`attribute`  
Attribute.

`value`  
Attribute value.

# Return Values

# Examples

<div class="example">

<div class="title">

`collator_set_attribute` example

</div>

```
<?php
$coll = collator_create('en_CA');
collator_set_attribute($coll, Collator::NORMALIZATION_MODE, Collator::ON);
?>

    
```

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_get_attribute`, `collator_set_strength`
