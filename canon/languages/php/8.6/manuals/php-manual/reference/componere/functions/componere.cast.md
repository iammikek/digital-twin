<!-- Source: PHP Documentation, php/doc-en, reference/componere/functions/componere.cast.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Componere\cast

Casting

# Description

    object Componere\cast(string $type, object $object)

# Parameters

`type`  
A user defined type

`object`  
An object with a user defined type compatible with Type

# Return Values

An `object` of type Type, cast from `object`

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
