<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/timer/clearAll.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Timer::clearAll

Clear all timers in the current process.

# Description

    bool Swoole\Timer::clearAll()

Clear all timers in the current process. As of Swoole 4.4.0.

# Return Values

`false` is returned when no timer has been created in this process yet. Only timers created from PHP are removed; internal timers are left in place.
