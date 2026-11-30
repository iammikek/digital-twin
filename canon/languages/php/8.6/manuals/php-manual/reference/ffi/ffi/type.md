<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::type

Creates an FFI\CType object from a C declaration

# Description

    FFI\CType FFI::type(string $type)

This function creates and returns a `FFI\CType` object for the given `string` containing a C type declaration. Any type declared for the instance is allowed.

# Parameters

`type`  
A valid C declaration as `string`.

# Return Values

Returns the freshly created `FFI\CType` object, or `null` on failure.

# Changelog

| Version | Description                                     |
|---------|-------------------------------------------------|
| 8.3.0   | Calling FFI::type statically is now deprecated. |
