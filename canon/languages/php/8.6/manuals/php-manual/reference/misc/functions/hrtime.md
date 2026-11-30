<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/hrtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

hrtime

Get the system's high resolution time

# Description

    array hrtime([bool $as_number = false])

Returns the system's high resolution time, counted from an arbitrary point in time. The delivered timestamp is monotonic and can not be adjusted.

# Parameters

`as_number`  
Whether the high resolution time should be returned as `array` or number.

# Return Values

Returns an array of integers in the form \[seconds, nanoseconds\], if the parameter `as_number` is false. Otherwise the nanoseconds are returned as `int` (64bit platforms) or `float` (32bit platforms). Returns `false` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | On macOS, the implementation now uses `clock_gettime_nsec_np(CLOCK_UPTIME_RAW)` instead of `mach_absolute_time()`. |

# Examples

<div class="example">

<div class="title">

`hrtime` usage

</div>

```
<?php
echo hrtime(true), PHP_EOL;
print_r(hrtime());
?>

    
```

    10444739687370679
    Array
    (
        [0] => 10444739
        [1] => 687464812
    )

        

</div>

# See Also

The

High resolution timing

extension

microtime

time_nanosleep
