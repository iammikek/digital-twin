<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::next

Move to the next entry

# Description

    void SplObjectStorage::next()

Moves the iterator to the next `object` in the storage.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::next` example

</div>

```
<?php
$s = new SplObjectStorage();

$o1 = new stdClass;
$o2 = new stdClass;

$s->offsetSet($o1, "d1");
$s->offsetSet($o2, "d2");

$s->rewind();
while($s->valid()) {
    $index  = $s->key();
    $object = $s->current(); // similar to current($s)

    var_dump($index);
    var_dump($object);
    $s->next();
}
?>

    
```

    int(0)
    object(stdClass)#2 (0) {
    }
    int(1)
    object(stdClass)#3 (0) {
    }

        

</div>

# See Also

SPLObjectStorage::rewind
