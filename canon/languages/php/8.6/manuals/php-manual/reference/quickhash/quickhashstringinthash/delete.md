<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::delete

This method deletes an entry from the hash

# Description

    bool QuickHashStringIntHash::delete(string $key)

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

`QuickHashStringIntHash::delete` example

</div>

```
<?php
$hash = new QuickHashStringIntHash( 1024 );
var_dump( $hash->exists( 'four' ) );
var_dump( $hash->add( 'four', 5 ) );
var_dump( $hash->get( 'four' ) );
var_dump( $hash->delete( 'four' ) );
var_dump( $hash->exists( 'four' ) );
var_dump( $hash->get( 'four' ) );
var_dump( $hash->delete( 'four' ) );
?>

   
```

    bool(false)
    bool(true)
    int(5)
    bool(true)
    bool(false)
    bool(false)
    bool(false)

       

</div>
