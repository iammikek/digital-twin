<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/timer/stats.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Timer::stats

Get timer statistics.

# Description

    array Swoole\Timer::stats()

Get timer statistics. As of Swoole 4.4.0.

# Return Values

Returns an array with the following keys:

`initialized`  
Whether the timer subsystem has been started. It is `false` until the first timer is created.

`num`  
The number of timers currently registered in the process.

`round`  
The current round of the timer loop.

# Examples

<div class="example">

<div class="title">

`Swoole\Timer::stats` example

</div>

```
<?php
$timer_id = Swoole\Timer::tick(1000, function () {});
var_dump(Swoole\Timer::stats());
Swoole\Timer::clear($timer_id);
?>

   
```

    array(3) {
      ["initialized"]=>
      bool(true)
      ["num"]=>
      int(1)
      ["round"]=>
      int(0)
    }

       

</div>
