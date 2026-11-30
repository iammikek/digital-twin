<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/memory-reset-peak-usage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

memory_reset_peak_usage

Reset the peak memory usage

# Description

    void memory_reset_peak_usage()

Resets the peak memory usage returned by the `memory_get_peak_usage` function.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`memory_reset_peak_usage` example

</div>

```
<?php

var_dump(memory_get_peak_usage());

$a = str_repeat("Hello", 424242);
var_dump(memory_get_peak_usage());

unset($a);
memory_reset_peak_usage();

$a = str_repeat("Hello", 2424);
var_dump(memory_get_peak_usage());

?>

    
```

    int(422440)
    int(2508672)
    int(399208)

        

</div>

# See Also

`memory_get_peak_usage`
