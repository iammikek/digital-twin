<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintset/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntSet::delete

This method deletes an entry from the set

# Description

    bool QuickHashIntSet::delete(int $key)

This method deletes an entry from the set, and returns whether the entry was deleted or not. Associated memory structures will not be freed immediately, but rather when the set itself is freed.

# Parameters

`key`  
The key of the entry to delete.

# Return Values

`true` when the entry was deleted, and `false` if the entry was not deleted.

# Examples

<div class="example">

<div class="title">

`QuickHashIntSet::delete` example

</div>

```
<?php
$set = new QuickHashIntSet( 1024 );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
var_dump( $set->delete( 4 ) );
var_dump( $set->exists( 4 ) );
var_dump( $set->delete( 4 ) );
?>

   
```

    bool(false)
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>
