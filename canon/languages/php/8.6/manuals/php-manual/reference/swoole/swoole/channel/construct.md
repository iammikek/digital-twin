<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/channel/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Channel::\_\_construct

Construct a Swoole Channel

# Description

public

Swoole\Channel::\_\_construct

string

size

Swoole channel is memory data structure works like Chan in Golang, implemented based on shared memory and mutex locks. It can be used as high performance message queue in memory. Construct a swoole channel with a fixed size. The minimum size of a swoole channel is 64KB. Exceptions will be thrown if there is not enough memory.

# Parameters

`size`  
The size of the Swoole channel.
