<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::get

This method retrieves a value from the hash by its key

# Description

    mixed QuickHashIntStringHash::get(int $key)

This method retrieves a value from the hash by its key.

# Parameters

`key`  
The key of the entry to retrieve.

# Return Values

The value if the key exists, or `null` if the key wasn't part of the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::get` example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 8 );
var_dump( $hash->get( 1 ) );

var_dump( $hash->add( 2, "two" ) );
var_dump( $hash->get( 2 ) );

var_dump( $hash->add( 3, 5 ) );
var_dump( $hash->get( 3 ) );
?>

   
```

    bool(false)
    bool(true)
    string(3) "two"
    bool(true)
    string(1) "5"

       

</div>
