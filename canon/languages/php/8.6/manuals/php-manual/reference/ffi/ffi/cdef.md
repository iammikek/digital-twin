<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/cdef.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::cdef

Creates a new FFI object

# Description

    FFI FFI::cdef([string $code = ""], [string $lib = null])

Creates a new FFI object.

# Parameters

`code`  
A string containing a sequence of declarations in regular C language (types, structures, functions, variables, etc). Actually, this string may be copy-pasted from C header files.

> [!NOTE]
> C preprocessor directives are not supported, i.e. `#include`, `#define` and CPP macros do not work.

`lib`  
The name of a shared library file, to be loaded and linked with the definitions.

> [!NOTE]
> If `lib` is omitted or `null`, platforms supporting `RTLD_DEFAULT` attempt to lookup symbols declared in `code` in the normal global scope. Other systems will fail to resolve these symbols.

# Return Values

Returns the freshly created `FFI` object.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | C functions returning `void` return a PHP `null` instead of `FFI\CType::TYPE_VOID`. |
| 8.0.0 | `lib` is nullable now. |
