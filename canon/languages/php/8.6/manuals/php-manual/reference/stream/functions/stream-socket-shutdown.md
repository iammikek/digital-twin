<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-socket-shutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_socket_shutdown

Shutdown a full-duplex connection

# Description

    bool stream_socket_shutdown(resource $stream, int $mode)

Shutdowns (partially or not) a full-duplex connection.

> [!NOTE]
> The associated buffer, or buffers, may or may not be emptied.

# Parameters

`stream`  
An open stream (opened with `stream_socket_client`, for example)

`mode`  
One of the following constants: `STREAM_SHUT_RD` (disable further receptions), `STREAM_SHUT_WR` (disable further transmissions) or `STREAM_SHUT_RDWR` (disable further receptions and transmissions).

# Return Values

# Errors/Exceptions

Throws a ValueError if `mode` is not `STREAM_SHUT_RD`, `STREAM_SHUT_WR` or `STREAM_SHUT_RDWR`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `mode` is invalid. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

A `stream_socket_shutdown` example

</div>

```
<?php

$server = stream_socket_server('tcp://127.0.0.1:1337');
$client = stream_socket_client('tcp://127.0.0.1:1337');

var_dump(fwrite($client, "hello"));

stream_socket_shutdown($client, STREAM_SHUT_WR);
var_dump(fwrite($client, "hello")); // doesn't work now

?>

    
```

    int(5)

    Notice: fwrite(): send of 5 bytes failed with errno=32 Broken pipe in test.php on line 9
    int(0)

        

</div>

# See Also

`fclose`
