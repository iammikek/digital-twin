<!-- Source: PHP Documentation, php/doc-en, reference/xhprof/functions/xhprof-sample-disable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xhprof_sample_disable

Stops xhprof sample profiler

# Description

    array xhprof_sample_disable()

Stops the sample mode xhprof profiler, and returns the profile info.

# Parameters

# Return Values

An `array` of xhprof sample data, from the run. Returns `null` if profiling is not enabled.

# Examples

<div class="example">

<div class="title">

`xhprof_sample_disable` example

</div>

```
<?php
xhprof_sample_enable();

for ($i = 0; $i <= 10000; $i++) {
    $a = strlen($i);
    $b = $i * $a;
    $c = rand();
}

$xhprof_data = xhprof_sample_disable();

print_r($xhprof_data);
?>

   
```

    Array
    (
        [1272935300.800000] => main()
        [1272935300.900000] => main()
    )

       

</div>
