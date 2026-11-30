<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/mysql/on.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\MySQL::on

Register callback function based on event name.

# Description

    void Swoole\MySQL::on(string $event_name, callable $callback)

Register callback function based on event name, current only 'close' event is supported.

# Parameters

`event_name`  

`callback`  

# Return Values
