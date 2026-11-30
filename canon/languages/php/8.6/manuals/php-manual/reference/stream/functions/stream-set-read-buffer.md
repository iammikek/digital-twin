<!-- Source: PHP Documentation, php/doc-en, reference/stream/functions/stream-set-read-buffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stream_set_read_buffer

Set read file buffering on the given stream

# Description

    int stream_set_read_buffer(resource $stream, int $size)

Sets the read buffer. It's the equivalent of `stream_set_write_buffer`, but for read operations.

# Parameters

`stream`  
The file pointer.

`size`  
A value of 0 disables read buffering, while a non-zero value enables it. For streams using PHP's built-in read buffering, the buffer size is determined by the stream's chunk size, which can be changed with `stream_set_chunk_size`.

# Return Values

Returns 0 on success, or another value if the request cannot be honored.

# See Also

stream_set_write_buffer
