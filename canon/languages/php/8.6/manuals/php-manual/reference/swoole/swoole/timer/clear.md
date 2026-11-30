<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/timer/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Timer::clear

Delete a timer by ID

# Description

    bool Swoole\Timer::clear(int $timer_id)

Deletes the timer with the given ID. Only timers created by the current process can be removed; timers belonging to other processes are not visible here.

# Parameters

`timer_id`  
The timer ID returned by Swoole\Timer::tick or Swoole\Timer::after.

# Return Values

`false` is returned when no timer with this ID exists in the current process, or when the ID refers to an internal timer.

# Examples

<div class="example">

<div class="title">

`Swoole\Timer::clear` example

</div>

```
<?php
$timer_id = Swoole\Timer::after(1000, function () {
    echo "never printed\n";
});
var_dump(Swoole\Timer::clear($timer_id));
?>

   
```

    bool(true)

       

</div>
