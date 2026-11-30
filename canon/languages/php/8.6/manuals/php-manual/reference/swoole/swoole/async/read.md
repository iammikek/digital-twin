<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/async/read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Async::read

Read file stream asynchronously.

# Description

    bool Swoole\Async::read(string $filename, callable $callback, [int $chunk_size], [int $offset])

# Parameters

`filename`  
The name of the file.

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
