<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/del.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::del

Remove a socket from reactor event listener

# Description

    bool Swoole\Event::del(mixed $sock)

Removes a socket from the reactor event listener.

> [!WARNING]
> Always call Event::del to unregister event monitoring prior to closing the socket. Failure to do so can result in memory leaks.

# Parameters

`sock`  
Socket file descriptor to remove.

# Return Values
