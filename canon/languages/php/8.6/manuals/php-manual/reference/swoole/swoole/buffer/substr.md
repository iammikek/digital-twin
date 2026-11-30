<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/buffer/substr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Buffer::substr

Read data from the memory buffer based on offset and length. Or remove data from the memory buffer.

# Description

    string Swoole\Buffer::substr(int $offset, [int $length], [bool $remove])

If \$remove is set to be true and \$offset is set to be 0, the data will be removed from the buffer. The memory for storing the data will be released when the buffer object is deconstructed.

# Parameters

`offset`  
The offset.

`length`  
The length.

`remove`  
Whether to remove the data from the memory buffer.

# Return Values

The data or string read from the memory buffer.
