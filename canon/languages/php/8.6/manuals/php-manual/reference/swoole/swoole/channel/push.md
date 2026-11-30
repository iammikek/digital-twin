<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/channel/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Channel::push

Write and push data into Swoole channel.

# Description

    bool Swoole\Channel::push(string $data)

Data can be any non-empty PHP variable, the variable will be serialized if it is not string type.

If size of the data is more than 8KB, swoole channel will use temp files storage.

The function will return true if the write operation is succeeded, or return false if there is not enough space.

# Parameters

`data`  
The data to push into the Swoole channel.

# Return Values

Whether the data is pushed into the Swoole channel.
