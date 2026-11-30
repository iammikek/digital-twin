<!-- Source: PHP Documentation, php/doc-en, reference/event/eventconfig/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventConfig::\_\_construct

Constructs EventConfig object

# Description

    EventConfig::__construct()

Constructs EventConfig object which could be passed to EventBase::\_\_construct constructor.

# Parameters

# Examples

<div class="example">

<div class="title">

`EventConfig::__construct` example

</div>

```
<?php
// Avoiding "select" method
$cfg = new EventConfig();
if ($cfg->avoidMethod("select")) {
    echo "'select' method avoided\n";
}

// Create event_base associated with the config
$base = new EventBase($cfg);

/* Now $base is configured to avoid select backend(method) */
?>

   
```

</div>

# See Also

EventBase::\_\_construct
