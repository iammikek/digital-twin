<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::getSize

Returns the number of elements in the hash

# Description

    int QuickHashStringIntHash::getSize()

Returns the number of elements in the hash.

# Parameters

# Return Values

The number of elements in the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashStringIntHash::getSize` example

</div>

```
<?php
$hash = new QuickHashStringIntHash( 8 );
var_dump( $hash->add( "two", 2 ) );
var_dump( $hash->add( "three", 5 ) );
var_dump( $hash->getSize() );
?>

   
```

    bool(true)
    bool(true)
    int(2)

       

</div>
