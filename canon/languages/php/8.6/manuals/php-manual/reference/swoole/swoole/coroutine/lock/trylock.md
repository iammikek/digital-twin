<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/coroutine/lock/trylock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Coroutine\Lock::trylock

Attempt to acquire the lock without blocking

# Description

    bool Swoole\Coroutine\Lock::trylock()

When calling the lock operation, if the lock is already held by another coroutine, the function will immediately return false without suspending the current coroutine or yielding CPU control. This non-blocking design allows the caller to flexibly handle contention situations, such as retrying, giving up, or executing other logic.

# Parameters

# Return Values

Returns `true` if the lock was acquired successfully, `false` if the lock is not available.
