<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash/savetofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntHash::saveToFile

This method stores an in-memory hash to disk

# Description

    void QuickHashIntHash::saveToFile(string $filename)

This method stores an existing hash to a file on disk, in the same format that QuickHashIntHash::loadFromFile can read.

# Parameters

`filename`  
The filename of the file to store the hash in.

# Return Values

# Examples

<div class="example">

<div class="title">

`QuickHashIntHash::saveToFile` example

</div>

```
<?php
$hash = new QuickHashIntHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, 43 ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, 52 ) );

$hash->saveToFile( '/tmp/test.hash' );
?>

   
```

</div>
