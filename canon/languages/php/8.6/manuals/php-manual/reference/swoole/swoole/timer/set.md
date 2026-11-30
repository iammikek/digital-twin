<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/timer/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Timer::set

Set timer-related parameters

# Description

    void Swoole\Timer::set(array $settings)

Sets the options used by the timers of the current process.

> [!WARNING]
> This method was deprecated in Swoole 4.6.0 and removed in Swoole 6.0.0. Use `swoole_async_set` instead.

# Parameters

`settings`  
An associative array of options. Only `enable_coroutine` is recognised: when set to `false`, the timer callbacks are executed directly instead of inside a newly created coroutine.

# Return Values
