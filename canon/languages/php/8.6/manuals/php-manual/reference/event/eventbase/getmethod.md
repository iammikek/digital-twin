<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/getmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::getMethod

Returns event method in use

# Description

    string EventBase::getMethod()

# Parameters

# Return Values

String representing used event method(backend).

# Examples

<div class="example">

<div class="title">

`EventBase::getMethod` example

</div>

```
<?php
$cfg = new EventConfig();
if ($cfg->avoidMethod("select")) {
    echo "'select' method avoided\n";
}

// Create event_base associated with the config
$base = new EventBase($cfg);
echo "Event method used: ", $base->getMethod(), PHP_EOL;

?>

   
```

    `select' method avoided
    Event method used: epoll

       

</div>

# See Also

EventBase::getFeatures
