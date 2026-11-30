<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntHash::getSize

Returns the number of elements in the hash

# Description

    int QuickHashIntHash::getSize()

Returns the number of elements in the hash.

# Parameters

# Return Values

The number of elements in the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashIntHash::getSize` example

</div>

```
<?php
$hash = new QuickHashIntHash( 8 );
var_dump( $hash->add( 2 ) );
var_dump( $hash->add( 3, 5 ) );
var_dump( $hash->getSize() );
?>

   
```

    bool(true)
    bool(true)
    int(2)

       

</div>
