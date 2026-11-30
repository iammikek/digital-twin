<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncevent/fire.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncEvent::fire

Fires/sets the event

# Description

    bool SyncEvent::fire()

Fires/sets a `SyncEvent` object. Lets multiple threads through that are waiting if the event object was created with a manual value of `true`.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncEvent::fire` example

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

SyncEvent::reset

SyncEvent::wait
