<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/addall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::addAll

Adds all objects from another storage

# Description

    int SplObjectStorage::addAll(SplObjectStorage $storage)

Adds all objects-data pairs from a different storage in the current storage.

# Parameters

`storage`  
The storage you want to import.

# Return Values

The number of objects in the storage.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::addAll` example

</div>

```
<?php
$o = new stdClass;
$a = new SplObjectStorage();
$a[$o] = "hello";

$b = new SplObjectStorage();
$b->addAll($a);
echo $b[$o]."\n";
?>

    
```

    hello

        

</div>

# See Also

SplObjectStorage::removeAll
