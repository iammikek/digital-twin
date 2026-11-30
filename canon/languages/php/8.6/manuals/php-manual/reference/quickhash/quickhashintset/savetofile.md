<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintset/savetofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntSet::saveToFile

This method stores an in-memory set to disk

# Description

    void QuickHashIntSet::saveToFile(string $filename)

This method stores an existing set to a file on disk, in the same format that QuickHashIntSet::loadFromFile can read.

# Parameters

`filename`  
The filename of the file to store the hash in.

# Return Values

# Examples

<div class="example">

<div class="title">

`QuickHashIntSet::saveToFile` example

</div>

```
<?php
$set = new QuickHashIntSet( 1024 );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );

$set->saveToFile( '/tmp/test.set' );
?>

   
```

</div>
