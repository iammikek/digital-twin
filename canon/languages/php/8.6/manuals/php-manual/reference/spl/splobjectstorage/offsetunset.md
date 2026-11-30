<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::offsetUnset

Removes an object from the storage

# Description

    void SplObjectStorage::offsetUnset(object $object)

Removes an `object` from the storage.

> [!NOTE]
> SplObjectStorage::offsetUnset is an alias of SplObjectStorage::detach.

# Parameters

`object`  
The `object` to remove.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::offsetUnset` example

</div>

```
<?php
$o = new stdClass;
$s = new SplObjectStorage();
$s->offsetSet($o);
var_dump(count($s));
$s->offsetUnset($o); // Similar to unset($s[$o])
var_dump(count($s));
?>

    
```

    int(1)
    int(0)

        

</div>

# See Also

SplObjectStorage::offsetGet, SplObjectStorage::offsetSet, SplObjectStorage::offsetExists
