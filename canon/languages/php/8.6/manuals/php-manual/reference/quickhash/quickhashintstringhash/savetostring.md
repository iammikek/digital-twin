<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/savetostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::saveToString

This method returns a serialized version of the hash

# Description

    string QuickHashIntStringHash::saveToString()

This method returns a serialized version of the hash in the same format that QuickHashIntStringHash::loadFromString can read.

# Parameters

# Return Values

This method returns a string containing a serialized format of the hash. Each element is stored as a four byte value in the Endianness that the current system uses.

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::saveToString` example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, "thirty four" ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 5, "fifty five" ) );

var_dump( $hash->saveToString() );
?>

   
```

</div>
