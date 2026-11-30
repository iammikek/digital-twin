<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/async/readfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Async::readFile

Read a file asynchronously.

# Description

    void Swoole\Async::readFile(string $filename, callable $callback)

# Parameters

`filename`  
The filename of the file being read.

`callback`  
    mixed callback(string $filename, string $content)

`filename`  
The name of the file.

`content`  
The content read from the file.
