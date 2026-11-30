<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntHash::get

This method retrieves a value from the hash by its key

# Description

    int QuickHashIntHash::get(int $key)

This method retrieves a value from the hash by its key.

# Parameters

`key`  
The key of the entry to retrieve.

# Return Values

The value if the key exists, or `null` if the key wasn't part of the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashIntHash::get` example

</div>

```
<?php
$hash = new QuickHashIntHash( 8 );
var_dump( $hash->get( 1 ) );

var_dump( $hash->add( 2 ) );
var_dump( $hash->get( 2 ) );

var_dump( $hash->add( 3, 5 ) );
var_dump( $hash->get( 3 ) );
?>

   
```

    bool(false)
    bool(true)
    int(1)
    bool(true)
    int(5)

       

</div>
