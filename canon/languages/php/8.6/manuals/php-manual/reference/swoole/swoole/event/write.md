<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::write

Write data to socket asynchronously

# Description

    bool Swoole\Event::write(mixed $fd, mixed $data)

Makes data sending asynchronous for stream/sockets resources.

> [!NOTE]
> If data is continuously written to a socket but the peer cannot read fast enough, the socket buffer will eventually fill up. In this case, the Swoole underlying layer will store the excess data in an in-memory buffer and wait for the writable event to trigger before attempting to write to the socket again. However, if the in-memory buffer also becomes full, Swoole will throw a "pipe buffer overflow, reactor will block" error and switch to blocking mode, pausing further writes until space becomes available.

> [!NOTE]
> The buffer-full return of false is an atomic operation—it guarantees either complete success (all data written) or total failure (nothing written).

> [!WARNING]
> Event::write cannot be used with SSL/TLS-encrypted streams or sockets (tunneled connections).

> [!WARNING]
> Upon successful execution, Event::write will automatically switch the \$socket to non-blocking mode.

# Parameters

`fd`  
File descriptor (stream/socket resource, integer, or object).

`data`  
Data to send (length must not exceed socket buffer size).

# Return Values

# Examples

<div class="example">

<div class="title">

`Swoole\Event::write` example

</div>

```
     
<?php
use Swoole\Event;

$fp = stream_socket_client('tcp://127.0.0.1:9501');
$data = str_repeat('A', 1024 * 1024*2);
Event::add($fp, function($fp) {
     echo fread($fp);
});
Event::write($fp, $data);
?>

    
```

</div>
