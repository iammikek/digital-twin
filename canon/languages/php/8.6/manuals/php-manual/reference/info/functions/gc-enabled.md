<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/gc-enabled.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gc_enabled

Returns status of the circular reference collector

# Description

    bool gc_enabled()

Returns status of the circular reference collector.

# Parameters

# Return Values

Returns `true` if the garbage collector is enabled, `false` otherwise.

# Examples

<div class="example">

<div class="title">

A `gc_enabled` example

</div>

```
<?php
if(gc_enabled()) gc_collect_cycles();
?>

    
```

</div>

# See Also

[Garbage Collection](#features.gc)
