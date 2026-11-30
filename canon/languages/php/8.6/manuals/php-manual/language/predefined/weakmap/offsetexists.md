<!-- Source: PHP Documentation, php/doc-en, language/predefined/weakmap/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

WeakMap::offsetExists

Checks whether a certain object is in the map

# Description

    bool WeakMap::offsetExists(object $object)

Checks whether the passed object is referenced in the map.

# Parameters

`object`  
Object to check for.

# Return Values

Returns `true` if the object is contained in the map, `false` otherwise.

# Notes

> [!NOTE]
> Like `isset`, this method returns `false` if the value associated with `object` is `null`, even though the object is still contained in the map.
