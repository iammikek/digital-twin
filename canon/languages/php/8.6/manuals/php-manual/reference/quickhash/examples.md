<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

<div class="example">

<div class="title">

Quickhash Example

</div>

```
<?php
$set = new QuickHashIntSet( 1024, QuickHashIntSet::CHECK_FOR_DUPES );
$set->add( 1 );
$set->add( 3 );

var_dump( $set->exists( 3 ) );
var_dump( $set->exists( 4 ) );

$set->saveToFile( "/tmp/test-set.set" );

$newSet = QuickHashIntSet::loadFromFile(
    "/tmp/test-set.set"
);

var_dump( $newSet->exists( 3 ) );
var_dump( $newSet->exists( 4 ) );
?>

  
```

    bool(true)
    bool(false)
    bool(true)
    bool(false)

      

</div>

<div class="example">

<div class="title">

Quickhash ArrayAccess Example

</div>

```
<?php
$hash = new QuickHashIntHash( 64 );

// Adding and updating hash entries.
$hash[3] = 145926;
$hash[3] = 1415926;
$hash[2] = 72;

// Checking if keys exist
var_dump( isset( $hash[3] ) );

// Removing hash entries
unset( $hash[2] );

// Retrieving the value stored for a hash
echo $hash[3], "\n";
?>

  
```

    bool(true)
    1415926

      

</div>

<div class="example">

<div class="title">

Quickhash Iterator Example

</div>

```
<?php
$hash = new QuickHashIntHash( 64 );

// Adding hash entries.
$hash[1] = 145926;
$hash[2] = 1415926;
$hash[3] = 72;
$hash[4] = 712314;
$hash[5] = -4234;

foreach( $hash as $key => $value )
{
    echo $key, ' => ', $value, "\n";
}
?>

  
```

    5 => -4234
    4 => 712314
    1 => 145926
    2 => 1415926
    3 => 72

      

</div>

<div class="example">

<div class="title">

Quickhash String Values Example

</div>

```
<?php
$hash = new QuickHashIntStringHash( 64 );

// Adding hash entries.
$hash[1] = "one million four hundred fifteen thousand nine hundred twenty six";
$hash->add( 2, "one more" );

foreach( $hash as $key => $value )
{
    echo $key, ' => ', $value, "\n";
}
?>

  
```

    1 => one million four hundred fifteen thousand nine hundred twenty six
    2 => one more

      

</div>
