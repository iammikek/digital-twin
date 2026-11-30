<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/savetostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::saveToString

This method returns a serialized version of the hash

# Description

    string QuickHashStringIntHash::saveToString()

This method returns a serialized version of the hash in the same format that QuickHashStringIntHash::loadFromString can read.

# Parameters

# Return Values

This method returns a serialized format of an existing hash, in the same format that QuickHashStringIntHash::loadFromString can read.

# Examples

<div class="example">

<div class="title">

`QuickHashStringIntHash::saveToString` example

</div>

```
<?php
$hash = new QuickHashStringIntHash( 1024 );
var_dump( $hash->add( "forty three", 42 ) );
var_dump( $hash->add( "fifty two", 52 ) );

var_dump( $hash->saveToString() );
?>

   
```

</div>
