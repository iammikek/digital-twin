<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/coroutine/lock/lock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Coroutine\Lock::lock

Acquire the lock, blocking if necessary

# Description

    bool Swoole\Coroutine\Lock::lock()

When executing the lock operation, if the lock is already held by another coroutine, the current coroutine will actively yield CPU control and enter a suspended state. When the coroutine holding the lock calls unlock(), the waiting coroutine will be awakened and try to acquire the lock again.

# Parameters

# Return Values

Returns `true` if the lock was acquired successfully, `false` otherwise.
