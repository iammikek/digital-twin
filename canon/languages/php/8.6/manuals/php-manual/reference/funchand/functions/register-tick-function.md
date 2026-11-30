<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/register-tick-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

register_tick_function

Register a function for execution on each tick

# Description

    true register_tick_function(callable $callback, mixed $args)

Registers the given `callback` to be executed when a [tick](#control-structures.declare.ticks) is called.

# Parameters

`callback`  
The function to register.

`args`  

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | Now has a return type of `true` instead of `bool`. |
| 8.5.0 | Tick handlers are now deactivated later during request shutdown: after all shutdown functions and destructors have run, and after the output handlers have been cleaned up. Previously they were deactivated at the very beginning of request shutdown, so tick functions were no longer called during shutdown functions, destructors, or output handling. See [the migration guide](#migration85.incompatible.core.tick-handlers) for details. |

# Examples

<div class="example">

<div class="title">

`register_tick_function` example

</div>

```
<?php
declare(ticks=1);

function my_tick_function($param) {
    echo "Tick callback function called with param: $param\n";
}

register_tick_function('my_tick_function', true);
?>

    
```

</div>

# See Also

[declare](#control-structures.declare), `unregister_tick_function`
