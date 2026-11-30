<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-object-hash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_object_hash

Return hash id for given object

# Description

    string spl_object_hash(object $object)

This function returns a unique identifier for the object. This id can be used as a hash key for storing objects, or for identifying an object, as long as the object is not destroyed. Once the object is destroyed, its hash may be reused for other objects. This behavior is similar to `spl_object_id`.

# Parameters

`object`  
Any object.

# Return Values

A string that is unique for each currently existing object and is always the same for each object.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.6.0   | This function has been deprecated. |

# Examples

<div class="example">

<div class="title">

A `spl_object_hash` example

</div>

```
<?php
$id = spl_object_hash($object);
$storage[$id] = $object;
?>

    
```

</div>

# Notes

> [!NOTE]
> When an object is destroyed, its hash may be reused for other objects.

> [!NOTE]
> Object hashes should be compared for identity with `===` and `!==`, because the returned hash could be a [numeric string](#language.types.numeric-strings). For example: `0000000000000e600000000000000000`.

# See Also

`spl_object_id`
