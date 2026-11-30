<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintset/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntSet::add

This method adds a new entry to the set

# Description

    bool QuickHashIntSet::add(int $key)

This method adds a new entry to the set, and returns whether the entry was added. Entries are by default always added unless `QuickHashIntSet::CHECK_FOR_DUPES` has been passed when the set was created.

# Parameters

`key`  
The key of the entry to add.

# Return Values

`true` when the entry was added, and `false` if the entry was not added.

# Examples

<div class="example">

<div class="title">

`QuickHashIntSet::add` example

</div>

```
<?php
echo "without dupe checking\n";
$set = new QuickHashIntSet( 1024 );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );

echo "\nwith dupe checking\n";
$set = new QuickHashIntSet( 1024, QuickHashIntSet::CHECK_FOR_DUPES );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
var_dump( $set->exists( 4 ) );
var_dump( $set->add( 4 ) );
?>

   
```

    without dupe checking
    bool(false)
    bool(true)
    bool(true)
    bool(true)

    with dupe checking
    bool(false)
    bool(true)
    bool(true)
    bool(false)

       

</div>
