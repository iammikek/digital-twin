<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/cycle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::cycle

Define a function to execute at the end of each event loop iteration

# Description

    bool Swoole\Event::cycle(callable $callback, [bool $before = false])

Defines a callback function to execute at the end (or beginning, if `before` is true) of each event loop iteration.

# Parameters

`callback`  
The function to execute. Set to `null` to clear a previously set cycle function.

`before`  
If `true`, the callback executes before the event loop; if `false`, after.

# Return Values

# Examples

<div class="example">

<div class="title">

Basic usage

</div>

```
     
<?php
Swoole\Timer::tick(2000, function ($id) {
    var_dump($id);
});

Swoole\Event::cycle(function () {
    echo "hello [1]\n";
    Swoole\Event::cycle(function () {
        echo "hello [2]\n";
        Swoole\Event::cycle(null);
    });
});

Swoole\Event::wait();

    
```

</div>
