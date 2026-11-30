<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash/savetostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntHash::saveToString

This method returns a serialized version of the hash

# Description

    string QuickHashIntHash::saveToString()

This method returns a serialized version of the hash in the same format that QuickHashIntHash::loadFromString can read.

# Parameters

# Return Values

This method returns a string containing a serialized format of the hash. Each element is stored as a four byte value in the Endianness that the current system uses.

# Examples

<div class="example">

<div class="title">

`QuickHashIntHash::saveToString` example

</div>

```
<?php
$hash = new QuickHashIntHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, 34 ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, 55 ) );

var_dump( $hash->saveToString() );
?>

   
```

</div>
