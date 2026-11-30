<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/async/write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Async::write

Write data to a file stream asynchronously.

# Description

    void Swoole\Async::write(string $filename, string $content, [int $offset], [callable $callback])

# Parameters

`filename`  
The filename being written.

`content`  
The content writing to the file.

`offset`  
The offset.

`callback`
