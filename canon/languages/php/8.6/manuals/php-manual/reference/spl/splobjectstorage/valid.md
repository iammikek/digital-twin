<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::valid

Returns if the current iterator entry is valid

# Description

    bool SplObjectStorage::valid()

Returns if the current iterator entry is valid.

# Parameters

# Return Values

Returns `true` if the iterator entry is valid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::valid` example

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
    echo $s->key()."\n";
    $s->next();
}
?>

    
```

    0
    1

        

</div>

# See Also

SplObjectStorage::current, SplObjectStorage::getInfo
