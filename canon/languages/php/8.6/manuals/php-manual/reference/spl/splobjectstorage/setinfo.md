<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/setinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::setInfo

Sets the data associated with the current iterator entry

# Description

    void SplObjectStorage::setInfo(mixed $info)

Associates data, or info, with the object currently pointed to by the iterator.

# Parameters

`info`  
The data to associate with the current iterator entry.

# Return Values

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::setInfo` example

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
    $s->setInfo("new");
    $s->next();
}
var_dump($s[$o1]);
var_dump($s[$o2]);
?>

    
```

    string(3) "new"
    string(3) "new"

        

</div>

# See Also

SplObjectStorage::current, SplObjectStorage::rewind, SplObjectStorage::key, SplObjectStorage::next, SplObjectStorage::valid, SplObjectStorage::getInfo
