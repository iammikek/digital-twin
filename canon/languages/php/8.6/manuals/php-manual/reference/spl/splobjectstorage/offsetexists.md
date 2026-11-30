<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::offsetExists

Checks whether an object exists in the storage

# Description

    bool SplObjectStorage::offsetExists(object $object)

Checks whether an `object` exists in the storage.

> [!NOTE]
> SplObjectStorage::offsetExists is an alias of SplObjectStorage::contains.

# Parameters

`object`  
The `object` to look for.

# Return Values

Returns `true` if the `object` exists in the storage, and `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::offsetExists` example

</div>

```
<?php
$s = new SplObjectStorage;
$o1 = new stdClass;
$o2 = new stdClass;

$s->offsetSet($o1);

var_dump($s->offsetExists($o1)); // Similar to isset($s[$o1])
var_dump($s->offsetExists($o2)); // Similar to isset($s[$o2])
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

SplObjectStorage::offsetSet, SplObjectStorage::offsetGet, SplObjectStorage::offsetUnset
