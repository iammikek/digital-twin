<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionreference/fromarrayelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionReference::fromArrayElement

Create a ReflectionReference from an array element

# Description

    ReflectionReference ReflectionReference::fromArrayElement(array $array, int $key)

Creates a `ReflectionReference` from an array element.

# Parameters

`array`  
The `array` which contains the potential reference.

`key`  
The key; either an `int` or a `string`.

# Return Values

Returns a `ReflectionReference` instance if `$array[$key]` is a reference, or `null` otherwise.

# Errors/Exceptions

If `array` is not an `array`, or `key` is not an `int` or `string`, a `TypeError` is thrown. If `$array[$key]` does not exist, a `ReflectionException` is thrown.
