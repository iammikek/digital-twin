<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-times.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_times

Get process times

# Description

    array posix_times()

Gets information about the current CPU usage.

# Parameters

# Return Values

Returns a hash of strings with information about the current process CPU usage. The indices of the hash are:

- ticks - the number of clock ticks that have elapsed since reboot.

- utime - user time used by the current process.

- stime - system time used by the current process.

- cutime - user time used by current process and children.

- cstime - system time used by current process and children.

The function returns `false` on failure.

# Examples

<div class="example">

<div class="title">

Example use of `posix_times`

</div>

```
<?php

$times = posix_times();

print_r($times);
?>

    
```

    Array
    (
        [ticks] => 25814410
        [utime] => 1
        [stime] => 1
        [cutime] => 0
        [cstime] => 0
    )

        

</div>

# Notes

> [!WARNING]
> This function isn't reliable to use, it may return negative values for high times.
