<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::get

This method retrieves a value from the hash by its key

# Description

    mixed QuickHashStringIntHash::get(string $key)

This method retrieves a value from the hash by its key.

# Parameters

`key`  
The key of the entry to retrieve.

# Return Values

The value if the key exists, or `null` if the key wasn't part of the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashStringIntHash::get` example

</div>

```
<?php
$hash = new QuickHashStringIntHash( 8 );
var_dump( $hash->get( "one" ) );

var_dump( $hash->add( "two", 2 ) );
var_dump( $hash->get( "two" ) );
?>

   
```

    bool(false)
    bool(true)
    int(2)

       

</div>
