<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_import

Process a PHP file importing function and class definitions, overwriting where appropriate

> [!WARNING]
> This feature has been *removed* in PECL runkit7 4.0.0.

# Description

    bool runkit7_import(string $filename, [int $flags])

Similar to `include`. However, any code residing outside of a function or class is simply ignored. Additionally, depending on the value of `flags`, any functions or classes which already exist in the currently running environment may be automatically overwritten by their new definitions.

# Parameters

`filename`  
Filename to import function and class definitions from

`flags`  
Bitwise OR of the [`RUNKIT7_IMPORT_*` family of constants](#runkit7.constants).

# Return Values
