<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/sort-with-sort-keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::sortWithSortKeys

collator_sort_with_sort_keys

Sort array using specified collator and sort keys

# Description

    bool Collator::sortWithSortKeys(array $array)

    bool collator_sort_with_sort_keys(Collator $object, array $array)

Similar to `collator_sort` but uses ICU sorting keys produced by ucol_getSortKey() to gain more speed on large arrays.

# Parameters

`object`  
`Collator` object.

`array`  
Array of strings to sort

# Return Values

# Examples

<div class="example">

<div class="title">

`collator_sort_with_sort_keys` example

</div>

```
<?php
$arr  = array( 'Köpfe', 'Kypper', 'Kopfe' );
$coll = collator_create( 'sv' );

collator_sort_with_sort_keys( $coll, $arr );
var_export( $arr );
?>

    
```

    array (
      0 => 'Kopfe',
      1 => 'Kypper',
      2 => 'Köpfe',
    )

        

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_sort`, `collator_asort`
