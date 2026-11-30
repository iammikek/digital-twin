<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/savetofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::saveToFile

This method stores an in-memory hash to disk

# Description

    void QuickHashIntStringHash::saveToFile(string $filename)

This method stores an existing hash to a file on disk, in the same format that loadFromFile() can read.

# Parameters

`filename`  
The filename of the file to store the hash in.

# Return Values

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::saveToFile` example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, "forty three" ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->add( 4, "fifty two" ) );

$hash->saveToFile( '/tmp/test.string.hash' );
?>

   
```

</div>
