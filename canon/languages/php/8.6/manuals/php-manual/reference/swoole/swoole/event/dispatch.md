<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/dispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::dispatch

Perform a single event loop iteration

# Description

    void Swoole\Event::dispatch()

The purpose of this function is to maintain compatibility with some frameworks. When a framework internally manages its own reactor loop, using Event::wait would allow Swoole's underlying layer to retain control, preventing the framework from taking over execution.

# Return Values

No return value.

# Examples

<div class="example">

<div class="title">

Manual event loop control

</div>

```
     
<?php
while (true) {
    Swoole\Event::dispatch();
}

    
```

</div>
