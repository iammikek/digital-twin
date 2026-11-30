<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload-functions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload_functions

Return all registered \_\_autoload() functions

# Description

    array spl_autoload_functions()

Get all registered \_\_autoload() functions.

# Parameters

# Return Values

An `array` of all registered \_\_autoload functions. If no function is registered, or the autoload queue is not activated, then the return value will be an empty array.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Return value was updated to always be an `array`; previously this function returned `false` if the autoload queue wasn't activated. |
