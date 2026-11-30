<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbase/getfeatures.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBase::getFeatures

Returns bitmask of features supported

# Description

    int EventBase::getFeatures()

Returns bitmask of features supported.

# Parameters

# Return Values

Returns integer representing a bitmask of supported features. See [EventConfig::FEATURE\_\* constants](#eventconfig.constants).

# Examples

<div class="example">

<div class="title">

`EventBase::getFeatures` example

</div>

```
<?php
// Avoiding "select" method
$cfg = new EventConfig();
if ($cfg->avoidMethod("select")) {
    echo "'select' method avoided\n";
}

$base = new EventBase($cfg);

echo "Features:\n";
$features = $base->getFeatures();
($features & EventConfig::FEATURE_ET) and print "ET - edge-triggered IO\n";
($features & EventConfig::FEATURE_O1) and print "O1 - O(1) operation for adding/deleting events\n";
($features & EventConfig::FEATURE_FDS) and print "FDS - arbitrary file descriptor types, and not just sockets\n";
?>

   
```

</div>

# See Also

EventBase::getMethod

EventConfig
