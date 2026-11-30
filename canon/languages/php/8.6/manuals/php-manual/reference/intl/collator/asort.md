<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/asort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::asort

collator_asort

Sort array maintaining index association

# Description

    bool Collator::asort(array $array, [int $flags = Collator::SORT_REGULAR])

    bool collator_asort(Collator $object, array $array, [int $flags = Collator::SORT_REGULAR])

This function sorts an array such that array indices maintain their correlation with the array elements they are associated with. This is used mainly when sorting associative arrays where the actual element order is significant. Array elements will have sort order according to current locale rules.

Equivalent to standard PHP `asort`.

# Parameters

`object`  
`Collator` object.

`array`  
Array of strings to sort.

`flags`  
Optional sorting type, one of the following:

- `Collator::SORT_REGULAR` - compare items normally (don't change types)

- `Collator::SORT_NUMERIC` - compare items numerically

- `Collator::SORT_STRING` - compare items as strings

Default `flags` value is `Collator::SORT_REGULAR`. It is also used if an invalid `flags` value has been specified.

# Return Values

# Examples

<div class="example">

<div class="title">

`collator_asort` example

</div>

```
<?php
$coll = collator_create( 'en_US' );
$arr = array(
     'a' => '100',
     'b' => '50',
     'c' => '7'
);
collator_asort( $coll, $arr, Collator::SORT_NUMERIC );
var_export( $arr );

collator_asort( $coll, $arr, Collator::SORT_STRING );
var_export( $arr );
?>

    
```

    array (
      'c' => '7',
      'b' => '50',
      'a' => '100',
    )array (
      'a' => '100',
      'b' => '50',
      'c' => '7',
    )

        

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_sort`, `collator_sort_with_sort_keys`
