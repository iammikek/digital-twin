<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncevent/reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncEvent::reset

Resets a manual event

# Description

    bool SyncEvent::reset()

Resets a `SyncEvent` object that has been fired/set. Only valid for manual event objects.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncEvent::reset` example

</div>

```
<?php
// In a web application:
$event = new SyncEvent("DemoApplication", true);
$event->wait();

// In a cron job:
$event = new SyncEvent("DemoApplication", true);
$event->reset();
/* ... Do some maintenance task(s) ... */
$event->fire();
?>

   
```

</div>

# See Also

SyncEvent::fire

SyncEvent::reset

SyncEvent::wait
