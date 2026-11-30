<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::delete

This method deletes an entry from the hash

# Description

    bool QuickHashIntStringHash::delete(int $key)

This method deletes an entry from the hash, and returns whether the entry was deleted or not. Associated memory structures will not be freed immediately, but rather when the hash itself is freed.

Elements can not be deleted when the hash is used in an iterator. The method will not throw an exception, but simply return `false` like would happen with any other deletion failure.

# Parameters

`key`  
The key of the entry to delete.

# Return Values

`true` when the entry was deleted, and `false` if the entry was not deleted.

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::delete` example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, "five" ) );
var_dump( $hash->delete( 4 ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->delete( 4 ) );
?>

   
```

    bool(false)
    bool(true)
    bool(true)
    bool(false)
    bool(false)

       

</div>
