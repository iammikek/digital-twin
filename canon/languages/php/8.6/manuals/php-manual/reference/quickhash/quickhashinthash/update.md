<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash/update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashIntHash::update

This method updates an entry in the hash with a new value

# Description

    bool QuickHashIntHash::update(int $key, int $value)

This method updates an entry with a new value, and returns whether the entry was update. If there are duplicate keys, only the first found element will get an updated value. Use `QuickHashIntHash::CHECK_FOR_DUPES` during hash creation to prevent duplicate keys from being part of the hash.

# Parameters

`key`  
The key of the entry to update.

`value`  
The new value to update the entry with.

# Return Values

`true` when the entry was found and updated, and `false` if the entry was not part of the hash already.

# Examples

<div class="example">

<div class="title">

`QuickHashIntHash::update` example

</div>

```
<?php
$hash = new QuickHashIntHash( 1024 );

var_dump( $hash->add( 141421, 173205 ) );
var_dump( $hash->update( 141421, 223606 ) );
var_dump( $hash->get( 141421 ) );
?>

   
```

    bool(true)
    bool(true)
    int(223606)

       

</div>
