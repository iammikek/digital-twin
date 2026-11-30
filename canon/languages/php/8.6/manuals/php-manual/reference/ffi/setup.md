<!-- Source: PHP Documentation, php/doc-en, reference/ffi/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

This extension requires the [libffi library](https://sourceware.org/libffi/) to be installed.

## Runtime Configuration

| Name                            | Default   | Changeable   | Changelog |
|---------------------------------|-----------|--------------|-----------|
| [ffi.enable](#ini.ffi.enable)   | "preload" | `INI_SYSTEM` |           |
| [ffi.preload](#ini.ffi.preload) | ""        | `INI_SYSTEM` |           |

FFI Configure Options

`ffi.enable` `string`  
Allows enabling (`"true"`) or disabling (`"false"`) FFI API usage, or restricting it only to the CLI SAPI and preloaded files (`"preload"`).

The FFI API restrictions only affect the `FFI` class, but not overloaded functions of `FFI\CData` objects. This means that it is possible to create some `FFI\CData` objects in preloaded files, and then to use these directly in PHP scripts.

`ffi.preload` `string`  
Allows preloading of FFI bindings during startup, which is not possible with FFI::load if [opcache.preload_user](#ini.opcache.preload-user) is set. This directive accepts a `DIRECTORY_SEPARATOR` delimited list of filenames. The preloaded bindings can be accessed by calling FFI::scope.
