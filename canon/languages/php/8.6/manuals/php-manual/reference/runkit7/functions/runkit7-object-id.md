<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-object-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_object_id

Return the integer object handle for given object

# Description

    int runkit7_object_id(object $obj)

This function is equivalent to `spl_object_id`.

This function returns a unique identifier for the object. The object id is unique for the lifetime of the object. Once the object is destroyed, its id may be reused for other objects. This behavior is similar to `spl_object_hash`.

# Parameters

`obj`  
Any object.

# Return Values

An integer identifier that is unique for each currently existing object and is always the same for each object.

# Notes

> [!NOTE]
> When an object is destroyed, its id may be reused for other objects.

# See Also

spl_object_id
