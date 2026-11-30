<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/sys-getloadavg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sys_getloadavg

Gets system load average

# Description

    array sys_getloadavg()

Returns three samples representing the average system load (the number of processes in the system run queue) over the last 1, 5 and 15 minutes, respectively. Returns `false` on failure.

# Parameters

# Return Values

Returns an `array` with three samples (last 1, 5 and 15 minutes).

# Examples

<div class="example">

<div class="title">

A `sys_getloadavg` example

</div>

```
<?php
$load = sys_getloadavg();
if ($load[0] > 0.80) {
    header('HTTP/1.1 503 Too busy, try again later');
    die('Server too busy. Please try again later.');
}
?>

    
```

</div>

# Notes
