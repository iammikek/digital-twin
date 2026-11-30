<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/spl-autoload-unregister.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

spl_autoload_unregister

Unregister given function as \_\_autoload() implementation

# Description

    bool spl_autoload_unregister(callable $callback)

Removes a function from the autoload queue. If the queue is activated and empty after removing the given function then it will be deactivated.

When this function results in the queue being deactivated, any \_\_autoload function that previously existed will not be reactivated.

# Parameters

`callback`  
The autoload function being unregistered.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Passing the `spl_autoload_call` function as a callback argument to unregister all autoloaders has been deprecated. Instead iterate over the return value of `spl_autoload_functions` and call `spl_autoload_unregister` on each value. |
