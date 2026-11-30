<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::unserialize

Unserializes a storage from its string representation

# Description

    void SplObjectStorage::unserialize(string $data)

Unserializes storage entries and attach them to the current storage.

# Parameters

`data`  
The serialized representation of a storage.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::unserialize` example

</div>

```
<?php
$s1 = new SplObjectStorage;
$s2 = new SplObjectStorage;
$o = new stdClass;
$s1[$o] = "data";

$s2->unserialize($s1->serialize());

var_dump(count($s2));
?>

    
```

    int(1)

        

</div>

# See Also

SplObjectStorage::serialize
