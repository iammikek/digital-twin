<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/unregister-tick-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

unregister_tick_function

De-register a function for execution on each tick

# Description

    void unregister_tick_function(callable $callback)

De-registers the function `callback` so it is no longer executed when a [tick](#control-structures.declare) is called.

# Parameters

`callback`  
The function to de-register.

# Return Values

# See Also

`register_tick_function`
