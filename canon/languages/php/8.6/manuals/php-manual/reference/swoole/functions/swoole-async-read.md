<!-- Source: PHP Documentation, php/doc-en, reference/swoole/functions/swoole-async-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

swoole_async_read

Read file stream asynchronously

# Description

    bool swoole_async_read(string $filename, callable $callback, [int $chunk_size = 65536], [int $offset = 0])

# Parameters

`filename`  
The filename of the file being read.

`callback`  
    mixed callback(string $filename, string $content)

`filename`  
The name of the file.

`content`  
The content read from the file stream.

`chunk_size`  
The chunk length.

`offset`  
The offset.

# Return Values

Whether the read is succeed.
