<!-- Source: PHP Documentation, php/doc-en, reference/ev/evperiodic/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvPeriodic::\_\_construct

Constructs EvPeriodic watcher object

# Description

public

EvPeriodic::\_\_construct

float

offset

string

interval

callable

reschedule_cb

callable

callback

mixed

data

null

int

priority

0

Constructs EvPeriodic watcher object and starts it automatically. EvPeriodic::createStopped method creates stopped periodic watcher.

# Parameters

`offset`  
See [Periodic watcher operation modes](#ev.periodic-modes)

`interval`  
See [Periodic watcher operation modes](#ev.periodic-modes)

`reschedule_cb`  
Reschedule callback. You can pass `null`. See [Periodic watcher operation modes](#ev.periodic-modes)

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Examples

<div class="example">

<div class="title">

Periodic timer. Use reschedule callback

</div>

```
<?php
// Tick each 10.5 seconds

function reschedule_cb ($watcher, $now) {
 return $now + (10.5 - fmod($now, 10.5));
}

$w = new EvPeriodic(0., 0., "reschedule_cb", function ($w, $revents) {
 echo time(), PHP_EOL;
});
Ev::run();
?>


   
```

</div>

<div class="example">

<div class="title">

Periodic timer. Tick every 10.5 seconds starting at now

</div>

```
<?php
// Tick every 10.5 seconds starting at now
$w = new EvPeriodic(fmod(Ev::now(), 10.5), 10.5, NULL, function ($w, $revents) {
 echo time(), PHP_EOL;
});
Ev::run();
?>

   
```

</div>

<div class="example">

<div class="title">

Hourly watcher

</div>

```
<?php
$hourly = EvPeriodic(0, 3600, NULL, function () {
 echo "once per hour\n";
});
?>

   
```

</div>

# See Also

Periodic watcher operation modes

EvTimer

EvPeriodic::createStopped
