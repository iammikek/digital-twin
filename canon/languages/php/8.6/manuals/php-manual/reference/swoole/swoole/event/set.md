<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/event/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Event::set

Modify event listener callbacks and mask

# Description

    bool Swoole\Event::set(mixed $sock, callable $read_callback, [callable $write_callback], [int $flags])

Modifies the event listener callbacks and mask for the given file descriptor.

> [!NOTE]
> When \$read_callback is not null, the readable event callback function will be modified to the specified function.

> [!NOTE]
> When \$write_callback is not null, the writable event callback function will be updated to the specified function.

> [!NOTE]
> Setting SWOOLE_EVENT_READ alone disables write event listening, while setting SWOOLE_EVENT_WRITE alone disables read event listening.

> [!WARNING]
> Swoole\Event::set replaces callbacks but does not free them. Specifying null for callbacks (e.g., read_callback/write_callback) preserves the existing callbacks instead of clearing them.

> [!WARNING]
> Listening for SWOOLE_EVENT_READ without a read_callback (or SWOOLE_EVENT_WRITE without a write_callback) will cause the operation to fail and return false.

# Parameters

`sock`  
File descriptor, stream resource, sockets resource, or object.

`read_callback`  
Callback function for readable events.

`write_callback`  
Callback function for writable events.

`flags`  
Event type mask (e.g. `SWOOLE_EVENT_READ`, `SWOOLE_EVENT_WRITE` or `SWOOLE_EVENT_READ` \| `SWOOLE_EVENT_WRITE`).

# Return Values
