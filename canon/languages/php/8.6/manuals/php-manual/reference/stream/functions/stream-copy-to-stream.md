<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-copy-to-stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_copy_to_stream

Copies data from one stream to another

# Description

    int stream_copy_to_stream(resource $from, resource $to, [int $length = null], [int $offset = 0], [resource $context = null])

Makes a copy of up to `length` bytes of data from `from` to `to`, starting at the current position in `from`, or at `offset` if it is greater than `0`. If `length` is `null`, all remaining content in `from` will be copied.

# Parameters

`from`  
The source stream

`to`  
The destination stream

`length`  
Maximum bytes to copy. By default all bytes left are copied.

`offset`  
If greater than `0`, the position in `from`, counted from the start of the stream, at which to start copying: `from` is first moved to that position, as with `fseek` and `SEEK_SET`. If `0` (the default) or negative, no seek is performed and copying starts at the current position in `from`.

`context`  

# Return Values

Returns the total count of bytes copied,.

# Changelog

| Version | Description                                 |
|---------|---------------------------------------------|
| 8.6.0   | The optional `context` parameter was added. |
| 8.0.0   | `length` is now nullable.                   |

# Examples

<div class="example">

<div class="title">

A `stream_copy_to_stream` example

</div>

```
<?php
$src = fopen('http://www.example.com', 'r');
$dest1 = fopen('first1k.txt', 'w');
$dest2 = fopen('remainder.txt', 'w');

echo stream_copy_to_stream($src, $dest1, 1024) . " bytes copied to first1k.txt\n";
echo stream_copy_to_stream($src, $dest2) . " bytes copied to remainder.txt\n";

?>

    
```

</div>

# Notes

> [!NOTE]
> When `from` is a socket stream in blocking mode, copying stops as soon as no data is received within the stream timeout, even if the end of the stream has not been reached. `false` may then be returned, even though the data read until then has already been written to `to`. This timeout defaults to [default_socket_timeout](#ini.default-socket-timeout) and can be changed with `stream_set_timeout`.

# See Also

`copy`
