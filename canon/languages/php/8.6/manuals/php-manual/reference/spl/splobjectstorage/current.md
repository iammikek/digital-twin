<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::current

Returns the current storage entry

# Description

    object SplObjectStorage::current()

Returns the current storage entry.

# Parameters

# Return Values

The `object` at the current iterator position.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | `SplObjectStorage::current` now throws an `Error` exception if the current position is invalid. Previously, `false` was returned instead. |

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::current` example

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

SplObjectStorage::rewind, SplObjectStorage::key, SplObjectStorage::next, SplObjectStorage::valid, SplObjectStorage::getInfo
