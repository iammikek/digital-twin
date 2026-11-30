<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-import-stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_import_stream

Import a stream

# Description

    Socket socket_import_stream(resource $stream)

Imports a stream that encapsulates a socket into a socket extension resource.

# Parameters

`stream`  
The stream resource to import.

# Return Values

Returns `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `Socket` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

`socket_import_stream` example

</div>

```
<?php
$stream = stream_socket_server("udp://0.0.0.0:58380", $errno, $errstr, STREAM_SERVER_BIND); 
$sock   = socket_import_stream($stream);
?>

    
```

</div>

# See Also

`stream_socket_server`
