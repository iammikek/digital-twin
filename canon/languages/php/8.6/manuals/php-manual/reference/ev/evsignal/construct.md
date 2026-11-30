<!-- Source: PHP Documentation, php/doc-en, reference/ev/evsignal/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvSignal::\_\_construct

Constructs EvSignal watcher object

# Description

public

EvSignal::\_\_construct

int

signum

callable

callback

mixed

data

null

int

priority

0

Constructs EvSignal watcher object and starts it automatically. For a stopped signal watcher consider using EvSignal::createStopped method.

# Parameters

`signum`  
Signal number. See constants exported by *pcntl* extension. See also `signal(7)` man page.

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Examples

<div class="example">

<div class="title">

Handle SIGTERM signal

</div>

```
<?php
$w = new EvSignal(SIGTERM, function ($watcher) {
    echo "SIGTERM received\n";
    $watcher->stop();
});

Ev::run();
?>

   
```

</div>

# See Also

EvSignal::createStopped
