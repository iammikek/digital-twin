<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::offsetGet

Returns the data associated with an

object

# Description

    mixed SplObjectStorage::offsetGet(object $object)

Returns the data associated with an `object` in the storage.

# Parameters

`object`  
The `object` to look for.

# Return Values

The data previously associated with the `object` in the storage.

# Errors/Exceptions

Throws `UnexpectedValueException` when `object` could not be found.

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::offsetGet` example

</div>

```
<?php
$s = new SplObjectStorage;

$o1 = new stdClass;
$o2 = new stdClass;

$s[$o1] = "hello";
$s->offsetSet($o2);


var_dump($s->offsetGet($o1)); // Similar to $s[$o1]
var_dump($s->offsetGet($o2)); // Similar to $s[$o2]
?>

    
```

    string(5) "hello"
    NULL

        

</div>

# See Also

SplObjectStorage::offsetSet, SplObjectStorage::offsetExists, SplObjectStorage::offsetUnset
