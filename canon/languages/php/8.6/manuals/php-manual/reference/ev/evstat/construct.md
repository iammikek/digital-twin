<!-- Source: PHP Documentation, php/doc-en, reference/ev/evstat/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvStat::\_\_construct

Constructs EvStat watcher object

# Description

public

EvStat::\_\_construct

string

path

float

interval

callable

callback

mixed

data

null

int

priority

0

Constructs EvStat watcher object and starts the watcher automatically.

# Parameters

`path`  
The path to wait for status changes on.

`interval`  
Hint on how quickly a change is expected to be detected and should normally be specified as `0.0` to let *libev* choose a suitable value.

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# Examples

<div class="example">

<div class="title">

Monitor changes of /var/log/messages

</div>

```
<?php

// Use 10 second update interval.
$w = new EvStat("/var/log/messages", 10, function ($w) {
    echo "/var/log/messages changed\n";

    $attr = $w->attr();

    if ($attr['nlink']) {
        printf("Current size: %ld\n", $attr['size']);
        printf("Current atime: %ld\n", $attr['atime']);
        printf("Current mtime: %ld\n", $attr['mtime']);
    } else {
        fprintf(STDERR, "`messages` file is not there!");
        $w->stop();
    }
});

?>

   
```

</div>
