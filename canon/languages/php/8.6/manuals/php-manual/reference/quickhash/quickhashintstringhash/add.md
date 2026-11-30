<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashintstringhash/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntStringHash::add

This method adds a new entry to the hash

# Description

    bool QuickHashIntStringHash::add(int $key, string $value)

This method adds a new entry to the hash, and returns whether the entry was added. Entries are by default always added unless `QuickHashIntStringHash::CHECK_FOR_DUPES` has been passed when the hash was created.

# Parameters

`key`  
The key of the entry to add.

`value`  
The value of the entry to add. If a non-string is passed, it will be converted to a string automatically if possible.

# Return Values

`true` when the entry was added, and `false` if the entry was not added.

# Examples

<div class="example">

<div class="title">

`QuickHashIntStringHash::add` example

</div>

```
<?php
echo "without dupe checking\n";
$hash = new QuickHashIntStringHash( 1024 );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->get( 4 ) );
var_dump( $hash->add( 4, "twenty two" ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->get( 4 ) );
var_dump( $hash->add( 4, "twelve" ) );

echo "\nwith dupe checking\n";
$hash = new QuickHashIntStringHash( 1024, QuickHashIntStringHash::CHECK_FOR_DUPES );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->get( 4 ) );
var_dump( $hash->add( 4, "seventy eight" ) );
var_dump( $hash->exists( 4 ) );
var_dump( $hash->get( 4 ) );
var_dump( $hash->add( 4, "nine" ) );
?>

   
```

    without dupe checking
    bool(false)
    bool(false)
    bool(true)
    bool(true)
    string(10) "twenty two"
    bool(true)

    with dupe checking
    bool(false)
    bool(false)
    bool(true)
    bool(true)
    string(13) "seventy eight"
    bool(false)

       

</div>
