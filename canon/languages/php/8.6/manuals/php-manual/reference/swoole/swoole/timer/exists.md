<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/timer/exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Timer::exists

Check if a timer is existed.

# Description

    bool Swoole\Timer::exists(int $timer_id)

Checks whether a timer with the given ID exists in the current process.

# Parameters

`timer_id`  
The timer ID returned by Swoole\Timer::tick or Swoole\Timer::after.

# Return Values

Returns `true` if a timer with this ID exists in the current process, `false` otherwise.
