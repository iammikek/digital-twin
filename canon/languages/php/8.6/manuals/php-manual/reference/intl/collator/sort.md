<!-- Source: PHP Documentation, php/doc-en, reference/intl/collator/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collator::sort

collator_sort

Sort array using specified collator

# Description

    bool Collator::sort(array $array, [int $flags = Collator::SORT_REGULAR])

    bool collator_sort(Collator $object, array $array, [int $flags = Collator::SORT_REGULAR])

This function sorts an array according to current locale rules.

Equivalent to standard PHP `sort` .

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

Default sorting type is `Collator::SORT_REGULAR`. It is also used if an invalid `flags` value has been specified.

# Return Values

# Examples

<div class="example">

<div class="title">

`collator_sort` example

</div>

```
<?php
$coll = collator_create( 'en_US' );
$arr  = array( 'at', 'às', 'as' );

var_export( $arr );
collator_sort( $coll, $arr );
var_export( $arr );
?>

    
```

    array (
      0 => 'at',
      1 => 'às',
      2 => 'as',
    )array (
      0 => 'as',
      1 => 'às',
      2 => 'at',
    )

        

</div>

# See Also

[Collator constants](#intl.collator-constants), `collator_asort`, `collator_sort_with_sort_keys`
