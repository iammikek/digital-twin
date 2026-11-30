<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::rewind

Rewind the iterator to the first storage element

# Description

    void SplObjectStorage::rewind()

Rewind the iterator to the first storage element.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::rewind` example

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
    $data   = $s->getInfo();

    var_dump($object);
    var_dump($data);
    $s->next();
}
?>

    
```

    object(stdClass)#2 (0) {
    }
    string(2) "d1"
    object(stdClass)#3 (0) {
    }
    string(2) "d2"

        

</div>

# See Also

SplObjectStorage::next
