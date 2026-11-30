<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintset/savetostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntSet::saveToString

This method returns a serialized version of the set

# Description

    string QuickHashIntSet::saveToString()

This method returns a serialized version of the set in the same format that QuickHashIntSet::loadFromString can read.

# Parameters

# Return Values

This method returns a string containing a serialized format of the set. Each element is stored as a four byte value in the Endianness that the current system uses.

# Examples

<div class="example">

<div class="title">

`QuickHashIntSet::saveToString` example

</div>

```
<?php
$set = new QuickHashIntSet( 1024 );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );

var_dump( $set->saveToString() );
?>

   
```

</div>
