<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/detach.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::detach

Removes an

object

from the storage

# Description

    void SplObjectStorage::detach(object $object)

Removes the `object` from the storage.

# Parameters

`object`  
The `object` to remove.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | This method has been deprecated in favor of SplObjectStorage::offsetUnset. |

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::detach` example

</div>

```
<?php
$o = new stdClass;
$s = new SplObjectStorage();
$s->attach($o);
var_dump(count($s));
$s->detach($o);
var_dump(count($s));
?>

    
```

    int(1)
    int(0)

        

</div>

# See Also

SplObjectStorage::attach, SplObjectStorage::removeAll
