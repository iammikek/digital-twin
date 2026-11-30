<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/atomic/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Atomic::\_\_construct

Construct a swoole atomic object.

# Description

public

Swoole\Atomic::\_\_construct

int

value

Swoole atomic object is an integer variable allows any processor to atomically test and modify. It is implemented based on CPU atomic instructions. The Swoole atomic variables have to defined before swoole_server-\>start.

Compare-and-swap (CAS) is an atomic instruction used in multithreading to achieve synchronization. It compares the content of a memory location with a given value and, only if they are the same, modifies the content of that memory location to a new given value.

# Parameters

`value`  
The value of the atomic object.
