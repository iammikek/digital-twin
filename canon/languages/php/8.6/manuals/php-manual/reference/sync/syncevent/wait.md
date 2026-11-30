<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncevent/wait.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncEvent::wait

Waits for the event to be fired/set

# Description

    bool SyncEvent::wait([int $wait = -1])

Waits for the `SyncEvent` object to be fired.

# Parameters

`wait`  
The number of milliseconds to wait for the event to be fired. A value of -1 is infinite.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncEvent::wait` example

</div>

```
<?php
// In a web application:
$event = new SyncEvent("GetAppReport");
$event->fire();

// In a cron job:
$event = new SyncEvent("GetAppReport");
$event->wait();
?>

   
```

</div>

# See Also

SyncEvent::fire
