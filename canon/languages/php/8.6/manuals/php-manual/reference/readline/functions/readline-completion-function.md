<!-- Source: PHP Documentation, php/doc-en, reference/readline/functions/readline-completion-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readline_completion_function

Registers a completion function

# Description

    bool readline_completion_function(callable $callback)

This function registers a completion function. This is the same kind of functionality you'd get if you hit your tab key while using Bash.

# Parameters

`callback`  
You must supply the name of an existing function which accepts a partial command line and returns an array of possible matches.

# Return Values
