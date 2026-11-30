<!-- Source: PHP Documentation, php/doc-en, reference/ev/evembed/sweep.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvEmbed::sweep

Make a single, non-blocking sweep over the embedded loop

# Description

    void EvEmbed::sweep()

Make a single, non-blocking sweep over the embedded loop. Works similarly to the following, but in the most appropriate way for embedded loops:

```
<?php
$other->start(Ev::RUN_NOWAIT);
?>

   
```

# Parameters

# Return Values

# See Also

EvWatcher::start
