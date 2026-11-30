<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::contains

Checks if the storage contains a specific object

# Description

    bool SplObjectStorage::contains(object $object)

Checks if the storage contains the `object` provided.

# Parameters

`object`  
The `object` to look for.

# Return Values

Returns `true` if the `object` is in the storage, `false` otherwise.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | This method has been deprecated in favor of SplObjectStorage::offsetExists. |

# Examples

<div class="example">

<div class="title">

`SplObjectStorage::contains` example

</div>

```
<?php
$o1 = new stdClass;
$o2 = new stdClass;

$s = new SplObjectStorage();

$s[$o1] = "hello";
var_dump($s->contains($o1));
var_dump($s->contains($o2));
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

SplObjectStorage::offsetExists
