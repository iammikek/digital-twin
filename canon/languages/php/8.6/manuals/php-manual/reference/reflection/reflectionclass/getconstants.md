<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getconstants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getConstants

Gets constants

# Description

    array ReflectionClass::getConstants([int $filter = null])

Gets all defined constants from a class, regardless of their visibility.

# Parameters

`filter`  
The optional filter, for filtering desired constant visibilities. It's configured using the [ReflectionClassConstant constants](#reflectionclassconstant.constants.modifiers), and defaults to all constant visibilities.

# Return Values

An `array` of constants, where the keys hold the name and the values the value of the constants.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `filter` has been added. |

# See Also

ReflectionClass::getConstant
