<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::getSize

Returns the number of elements in the hash

# Description

    int QuickHashIntStringHash::getSize()

Returns the number of elements in the hash.

# Parameters

# Return Values

The number of elements in the hash.

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::getSize` example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 8 );
var_dump( $hash->add( 2, "two" ) );
var_dump( $hash->add( 3, 5 ) );
var_dump( $hash->getSize() );
?>

   
```

    bool(true)
    bool(true)
    int(2)

       

</div>
