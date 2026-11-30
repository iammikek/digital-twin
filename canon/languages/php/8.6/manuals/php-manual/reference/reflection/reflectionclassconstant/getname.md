<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclassconstant/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClassConstant::getName

Get name of the constant

# Description

    string ReflectionClassConstant::getName()

# Parameters

# Return Values

Returns the constant's name.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Throws an `Error` in case the name property has not been initialized. Previously, the method returned `false` on failure. |
