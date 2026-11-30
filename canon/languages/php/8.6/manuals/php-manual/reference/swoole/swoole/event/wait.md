<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/wait.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::wait

Start event loop

# Description

    void Swoole\Event::wait()

Starts the event loop. Place this at the end of your PHP program.

# Return Values

No return value.

# Examples

<div class="example">

<div class="title">

`Swoole\Event::wait` example

</div>

```
     
<?php
Swoole\Timer::tick(1000, function () {
    echo "hello\n";
});

Swoole\Event::wait();
?>

    
```

</div>
