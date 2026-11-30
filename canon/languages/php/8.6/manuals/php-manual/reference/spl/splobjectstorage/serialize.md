<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/serialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::serialize

Serializes the storage

# Description

    string SplObjectStorage::serialize()

Returns a string representation of the storage.

# Parameters

# Return Values

A string representing the storage.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::serialize` example

</div>

```
<?php
$s = new SplObjectStorage;
$o = new stdClass;
$s[$o] = "data";

echo $s->serialize()."\n";
?>

    
```

    x:i:1;O:8:"stdClass":0:{},s:4:"data";;m:a:0:{}

        

</div>

# See Also

SplObjectStorage::unserialize
