<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/isset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::isset

Check if a socket is being monitored in the event loop

# Description

    bool Swoole\Event::isset(mixed $fd, [int $events = SWOOLE_EVENT_READ | SWOOLE_EVENT_WRITE])

Checks whether the specified file descriptor is being monitored for the given event types in the event loop.

# Parameters

`fd`  
File descriptor (stream/socket resource, integer, or object).

`events`  
Event types to check (bitmask of `SWOOLE_EVENT_READ` and/or `SWOOLE_EVENT_WRITE`).

# Return Values

# Examples

<div class="example">

<div class="title">

Checking event monitoring status

</div>

```
     
<?php
$fp = stream_socket_client("tcp://www.qq.com:80");
Swoole\Event::add($fp, function ($fp) {
    echo fread($fp, 8192);
}, null, SWOOLE_EVENT_READ);

var_dump(Swoole\Event::isset($fp, SWOOLE_EVENT_READ)); // Output: true
var_dump(Swoole\Event::isset($fp, SWOOLE_EVENT_WRITE)); // Output: false

    
```

</div>
