<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::offsetSet

Associates data to an object in the storage

# Description

    void SplObjectStorage::offsetSet(object $object, [mixed $info = null])

Associate data to an `object` in the storage.

> [!NOTE]
> SplObjectStorage::offsetSet is an alias of SplObjectStorage::attach.

# Parameters

`object`  
The `object` to associate data with.

`info`  
The data to associate with the `object`.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::offsetSet` example

</div>

```
<?php
$s = new SplObjectStorage;

$o1 = new stdClass;

$s->offsetSet($o1, "hello"); // Similar to $s[$o1] = "hello";

var_dump($s[$o1]);
?>

    
```

    string(5) "hello"

        

</div>

# See Also

SplObjectStorage::attach, SplObjectStorage::offsetGet, SplObjectStorage::offsetExists, SplObjectStorage::offsetUnset
