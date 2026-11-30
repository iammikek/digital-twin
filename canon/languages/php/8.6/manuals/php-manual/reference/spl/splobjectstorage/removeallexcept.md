<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/removeallexcept.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::removeAllExcept

Removes all objects except for those contained in another storage from the current storage

# Description

    int SplObjectStorage::removeAllExcept(SplObjectStorage $storage)

Removes all objects except for those contained in another storage from the current storage.

# Parameters

`storage`  
The storage containing the elements to retain in the current storage.

# Return Values

Returns the number of remaining objects.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::removeAllExcept` example

</div>

```
<?php
$a = (object) 'a'; 
$b = (object) 'b'; 
$c = (object) 'c'; 

$foo = new SplObjectStorage;
$foo->offsetSet($a);
$foo->offsetSet($b);

$bar = new SplObjectStorage;
$bar->offsetSet($b);
$bar->offsetSet($c);

$foo->removeAllExcept($bar);
var_dump($foo->offsetExists($a));
var_dump($foo->offsetExists($b));
?>

    
```

    bool(false)
    bool(true)

        

</div>
