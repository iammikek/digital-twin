<!-- Source: PHP Documentation, php/doc-en, reference/event/eventconfig/requirefeatures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventConfig::requireFeatures

Enters a required event method feature that the application demands

# Description

    bool EventConfig::requireFeatures(int $feature)

Enters a required event method feature that the application demands

# Parameters

`feature`  
Bitmask of required features. See [ `EventConfig::FEATURE_*` constants](#eventconfig.constants)

# Return Values

# Examples

<div class="example">

<div class="title">

`EventConfig::requireFeatures` example

</div>

```
<?php
$cfg = new EventConfig();

// Create event_base associated with the config
$base = new EventBase($cfg);

// Require FDS feature
if ($cfg->requireFeatures(EventConfig::FEATURE_FDS)) {
    echo "FDS feature is now required\n";

    $base = new EventBase($cfg);
    ($base->getFeatures() & EventConfig::FEATURE_FDS)
        and print "FDS - arbitrary file descriptor types, and not just sockets\n";
}
?>

   
```

    FDS feature is now required
    FDS - arbitrary file descriptor types, and not just sockets

       

</div>

# See Also

EventBase::getFeatures
