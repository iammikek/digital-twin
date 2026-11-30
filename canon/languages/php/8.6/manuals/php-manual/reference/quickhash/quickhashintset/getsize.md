<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintset/getsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntSet::getSize

Returns the number of elements in the set

# Description

    int QuickHashIntSet::getSize()

Returns the number of elements in the set.

# Parameters

# Return Values

The number of elements in the set.

# Examples

<div class="example">

<div class="title">

`QuickHashIntSet::getSize` example

</div>

```
<?php
$set = new QuickHashIntSet( 8 );
var_dump( $set->add( 2 ) );
var_dump( $set->add( 3 ) );
var_dump( $set->getSize() );
?>

   
```

    bool(true)
    bool(true)
    int(2)

       

</div>
