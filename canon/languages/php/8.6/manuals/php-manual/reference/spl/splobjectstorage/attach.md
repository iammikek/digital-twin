<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/attach.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::attach

Adds an object in the storage

# Description

    void SplObjectStorage::attach(object $object, [mixed $info = null])

Adds an `object` inside the storage, and optionally associate it to some data.

This method is an alias of SplObjectStorage::offsetSet.

# Parameters

`object`  
The `object` to add.

`info`  
The data to associate with the `object`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | This method has been deprecated in favor of SplObjectStorage::offsetSet. |

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::attach` example

</div>

```
<?php
$o1 = new stdClass;
$o2 = new stdClass;
$s = new SplObjectStorage();
$s->attach($o1); // similar to $s[$o1] = NULL;
$s->attach($o2, "hello"); // similar to $s[$o2] = "hello";

var_dump($s[$o1]);
var_dump($s[$o2]);

?>

    
```

    NULL
    string(5) "hello"

        

</div>

# See Also

SplObjectStorage::detach, SplObjectStorage::offsetSet
