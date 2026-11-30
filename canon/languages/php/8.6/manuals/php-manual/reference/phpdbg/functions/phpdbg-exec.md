<!-- Source: PHP Documentation, php/doc-en, reference/phpdbg/functions/phpdbg-exec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

phpdbg_exec

Attempts to set the execution context

# Description

    string phpdbg_exec(string $context)

# Parameters

`context`  

# Return Values

If the execution context was set previously it is returned. If the execution context was not set previously `true` is returned. If the request to set the context fails, `false` is returned, and an `E_WARNING` raised.
