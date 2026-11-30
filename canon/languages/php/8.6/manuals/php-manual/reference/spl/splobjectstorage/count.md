<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::count

Returns the number of objects in the storage

# Description

    int SplObjectStorage::count([int $mode = COUNT_NORMAL])

Counts the number of objects in the storage.

# Parameters

`mode`  
If the optional `mode` parameter is set to `COUNT_RECURSIVE` (or 1), `SplObjectStorage::count` will recursively count the storage.

# Return Values

The number of objects in the storage.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::count` example

</div>

```
<?php
$s = new SplObjectStorage();
$o1 = new stdClass;
$o2 = new stdClass;

$s->offsetSet($o1);
$s->offsetSet($o2);
$s->offsetSet($o1);
var_dump($s->count());
var_dump(count($s));
?>

    
```

    int(2)
    int(2)

        

</div>

# See Also

SplObjectStorage::attach, SplObjectStorage::detach
