<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-object-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_object_id

Return the integer object handle for given object

# Description

    int spl_object_id(object $object)

This function returns a unique identifier for the object. The object id is unique for the lifetime of the object. Once the object is destroyed, its id may be reused for other objects. This behavior is similar to `spl_object_hash`.

# Parameters

`object`  
Any object.

# Return Values

An integer identifier that is unique for each currently existing object and is always the same for each object.

# Examples

<div class="example">

<div class="title">

A `spl_object_id` example

</div>

```
<?php
$id = spl_object_id($object);
$storage[$id] = $object;
?>

    
```

</div>

# Notes

> [!NOTE]
> When an object is destroyed, its id may be reused for other objects.
