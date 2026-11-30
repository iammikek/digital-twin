<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole.timer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Millisecond precision timer. The underlying implementation is based on epoll_wait and setitimer, using a min-heap data structure that supports adding a large number of timers.

</div>

<div data-wrapper="1" role="class">

In synchronous I/O processes, such as the Manager and TaskWorker processes, it is implemented using setitimer and signals.

</div>

<div data-wrapper="1" role="class">

In asynchronous I/O processes, it is implemented using the timeout of epoll_wait/kevent/poll/select.

</div>

<div data-wrapper="1" role="class">

The underlying system does not support timers with a delay of `0`; values below `1` millisecond emit an `E_WARNING` and the call fails. This differs from languages such as Node.js. Swoole\Event::defer may be used to achieve similar functionality.

</div>

```
<?php
Swoole\Event::defer(function () {
  echo "hello\n";
});
?>

    
```

<div data-wrapper="1" role="class">

Timer Correction: The execution time of the timer callback function does not affect the timing of the next timer execution. For example, setting a tick timer of 10ms after 0.002s, the first callback will be executed at 0.012s, if the callback function takes 5ms to execute, the next timer will still trigger at 0.022s, not at 0.027s.

</div>

<div data-wrapper="1" role="class">

However, if the execution time of the timer callback function is too long, even covering the time of the next timer execution, the underlying system will perform time correction, discarding the expired behavior and triggering the timer callback at the next available time. For example, if the callback function at 0.012s takes 15ms to execute, causing the timer at 0.022s to be delayed, the timer callback will be triggered again at 0.032s.

</div>

<div data-wrapper="1" role="class">

By default, when a timer is triggered, a coroutine is automatically created to execute the callback function. This can be disabled with `swoole_async_set`.

</div>

> [!WARNING]
> Timer only works within the current process space.

> [!WARNING]
> Timer is purely asynchronous and incompatible with synchronous I/O functions.

> [!WARNING]
> Timer execution may experience minor timing deviations.

# Class synopsis

<div data-wrapper="1" role="class">

Swoole\Timer

</div>

<div data-wrapper="1" role="class">

Swoole\Timer

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
