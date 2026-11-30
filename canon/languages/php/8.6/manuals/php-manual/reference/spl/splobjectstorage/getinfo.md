<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/getinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::getInfo

Returns the data associated with the current iterator entry

# Description

    mixed SplObjectStorage::getInfo()

Returns the data, or info, associated with the object pointed by the current iterator position.

# Parameters

# Return Values

The data associated with the current iterator position.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::getInfo` example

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

SplObjectStorage::current, SplObjectStorage::rewind, SplObjectStorage::key, SplObjectStorage::next, SplObjectStorage::valid, SplObjectStorage::setInfo
