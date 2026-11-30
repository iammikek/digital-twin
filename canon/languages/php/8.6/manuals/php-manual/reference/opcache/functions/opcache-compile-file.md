<!-- Source: PHP Documentation, php/doc-en, reference/opcache/functions/opcache-compile-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

opcache_compile_file

Compiles and caches a PHP script without executing it

# Description

    bool opcache_compile_file(string $filename)

This function compiles a PHP script and adds it to the opcode cache without executing it. This can be used to prime the cache after a Web server restart by pre-caching files that will be included in later requests.

# Parameters

`filename`  
The path to the PHP script to be compiled.

# Return Values

Returns `true` if `filename` was compiled successfully .

# Errors/Exceptions

If `filename` cannot be loaded or compiled, an error of level `E_WARNING` is generated. You may use [@](#language.operators.errorcontrol) to suppress this warning.

# See Also

opcache_invalidate
