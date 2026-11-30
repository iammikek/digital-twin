<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload

Default implementation for \_\_autoload()

# Description

    void spl_autoload(string $class, [string $file_extensions = null])

This function is intended to be used as a default implementation for `__autoload`. If nothing else is specified and `spl_autoload_register` is called without any parameters then `spl_autoload` will be used for any later call to `__autoload`.

# Parameters

`class`  
The name of the class being instantiated. When calling the function, the name of the class with the namespace is passed to the parameter. The `class` will not contain the leading backslash of a fully-qualified identifier.

`file_extensions`  
By default it checks all [include_path](#ini.include-path)s to contain filenames built up by the lowercase class name appended by the filename extensions `.inc` and `.php`.

# Return Values

# Errors/Exceptions

Throws `LogicException` when the class is not found and there are no other autoloaders registered.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.0.0   | `file_extensions` is now nullable. |
