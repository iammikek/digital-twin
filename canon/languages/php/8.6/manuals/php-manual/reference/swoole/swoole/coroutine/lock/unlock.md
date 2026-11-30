<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/coroutine/lock/unlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Coroutine\Lock::unlock

Release the lock

# Description

    bool Swoole\Coroutine\Lock::unlock()

# Unlock Behavior

1.  *With io_uring futex:* the system will precisely wake up one coroutine in the waiting queue.

2.  *Without io_uring futex:* waiting coroutines need to wait for their backoff time to end and compete to reacquire the lock.

# Parameters

# Return Values

Returns `true` if the lock was released successfully, `false` otherwise.
