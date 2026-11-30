<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-socket-pair.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_socket_pair

Creates a pair of connected, indistinguishable socket streams

# Description

    array stream_socket_pair(int $domain, int $type, int $protocol, [resource $context = null])

`stream_socket_pair` creates a pair of connected, indistinguishable socket streams. This function is commonly used in IPC (Inter-Process Communication).

# Parameters

`domain`  
The protocol family to be used: `STREAM_PF_INET`, `STREAM_PF_INET6` or `STREAM_PF_UNIX`

`type`  
The type of communication to be used: `STREAM_SOCK_DGRAM`, `STREAM_SOCK_RAW`, `STREAM_SOCK_RDM`, `STREAM_SOCK_SEQPACKET` or `STREAM_SOCK_STREAM`

`protocol`  
The protocol to be used: `STREAM_IPPROTO_ICMP`, `STREAM_IPPROTO_IP`, `STREAM_IPPROTO_RAW`, `STREAM_IPPROTO_TCP` or `STREAM_IPPROTO_UDP`

`context`  
The warning raised when the sockets cannot be created is not affected by these options.

> [!NOTE]
> Please consult the [Streams constant list](#stream.constants) for further details on each constant.

# Return Values

Returns an `array` with the two socket resources on success, or `false` on failure.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.6.0   | The optional `context` parameter was added. |

# Examples

<div class="example">

<div class="title">

A `stream_socket_pair` example

</div>

This example shows the basic usage of `stream_socket_pair` in Inter-Process Communication.

```
<?php

$sockets = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);
$pid     = pcntl_fork();

if ($pid == -1) {
     die('could not fork');

} else if ($pid) {
     /* parent */
    fclose($sockets[0]);

    fwrite($sockets[1], "child PID: $pid\n");
    echo fgets($sockets[1]);

    fclose($sockets[1]);

} else {
    /* child */
    fclose($sockets[1]);

    fwrite($sockets[0], "message from child\n");
    echo fgets($sockets[0]);

    fclose($sockets[0]);
}

?>

    
```

    child PID: 1378
    message from child

        

</div>
