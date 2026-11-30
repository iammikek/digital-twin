<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/removeall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::removeAll

Removes objects contained in another storage from the current storage

# Description

    int SplObjectStorage::removeAll(SplObjectStorage $storage)

Removes objects contained in another storage from the current storage.

# Parameters

`storage`  
The storage containing the elements to remove.

# Return Values

Returns the number of remaining objects.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::removeAll` example

</div>

```
<?php
$o1 = new stdClass;
$o2 = new stdClass;
$a = new SplObjectStorage();
$a[$o1] = "foo";

$b = new SplObjectStorage();
$b[$o1] = "bar";
$b[$o2] = "gee";

var_dump(count($b));
$b->removeAll($a);
var_dump(count($b));
?>

    
```

    int(2)
    int(1)

        

</div>

# See Also

SplObjectStorage::addAll
