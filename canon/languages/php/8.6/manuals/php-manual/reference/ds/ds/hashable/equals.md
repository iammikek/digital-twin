<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/hashable/equals.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Hashable::equals

Determines whether an object is equal to the current instance

# Description

    bool Ds\Hashable::equals(object $obj)

Determines whether another object is equal to the current instance.

This method allows objects to be used as keys in structures such as `Ds\Map` and `Ds\Set`, or any other lookup structure that honors this interface.

> [!NOTE]
> It's guaranteed that `obj` is an instance of the same class.

> [!CAUTION]
> It's important that objects which are equal also have the same hash value. See `Ds\Hashable::hash`.

# Parameters

`obj`  
The object to compare the current instance to, which is always an instance of the same class.

# Return Values

`true` if equal, `false` otherwise.
