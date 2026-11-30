<!-- Source: PHP Documentation, php/doc-en, reference/componere/functions/componere.cast_by_ref.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\cast_by_ref

Casting

# Description

    object Componere\cast_by_ref(string $type, object $object)

# Parameters

type  
A user defined type

`object`  
An object with a user defined type compatible with Type

# Return Values

An `object` of type Type, cast from `object`, where members are references to `object` members

# Errors/Exceptions

> [!WARNING]
> Shall throw `InvalidArgumentException` if the type of `object` is or is derived from an internal class

> [!WARNING]
> Shall throw `InvalidArgumentException` if Type is an interface

> [!WARNING]
> Shall throw `InvalidArgumentException` if Type is a trait

> [!WARNING]
> Shall throw `InvalidArgumentException` if Type is an abstract

> [!WARNING]
> Shall throw `InvalidArgumentException` if Type is not compatible with the type of `object`

# See Also
