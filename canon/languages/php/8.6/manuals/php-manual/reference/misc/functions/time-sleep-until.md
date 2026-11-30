<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/time-sleep-until.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

time_sleep_until

Make the script sleep until the specified time

# Description

    bool time_sleep_until(float $timestamp)

Makes the script sleep until the specified `timestamp`.

# Parameters

`timestamp`  
The timestamp when the script should wake.

# Return Values

# Errors/Exceptions

If the specified `timestamp` is in the past, this function will generate a `E_WARNING`.

# Examples

<div class="example">

<div class="title">

A `time_sleep_until` example

</div>

```
<?php

//returns false and generates a warning
var_dump(time_sleep_until(time()-1));

// may only work on faster computers, will sleep up to 0.2 seconds
var_dump(time_sleep_until(microtime(true)+0.2));

?>

    
```

</div>

# Notes

> [!NOTE]
> All signals will be delivered after the script wakes up.

# See Also

`sleep`, `usleep`, `time_nanosleep`, `set_time_limit`
