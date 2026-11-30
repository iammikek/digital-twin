<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/savetofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::saveToFile

This method stores an in-memory hash to disk

# Description

    void QuickHashStringIntHash::saveToFile(string $filename)

This method stores an existing hash to a file on disk, in the same format that loadFromFile() can read.

# Parameters

`filename`  
The filename of the file to store the hash in.

# Return Values

# Examples

<div class="example">

<div class="title">

`QuickHashStringIntHash::saveToFile` example

</div>

```
<?php
$hash = new QuickHashStringIntHash( 1024 );
var_dump( $hash->add( "forty three", 42 ) );
var_dump( $hash->add( "fifty two", 52 ) );

$hash->saveToFile( '/tmp/test.hash.string' );
?>

   
```

</div>
