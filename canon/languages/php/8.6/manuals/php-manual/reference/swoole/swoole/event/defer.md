<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/defer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::defer

Execute a function at the start of the next event loop

# Description

    void Swoole\Event::defer(callable $callback_function)

Schedules a function to run at the start of the next event loop iteration.

# Parameters

`callback_function`  
Callback function to execute (no parameters allowed; use `use` for closure variables).

# Return Values

No return value.

# Examples

<div class="example">

<div class="title">

`Swoole\Event::defer` example

</div>

```
     
<?php
Swoole\Event::defer(function(){
    echo "After EventLoop\n";
});
?>

    
```

</div>
