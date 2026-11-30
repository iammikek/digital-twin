<!-- Source: PHP Documentation, php/doc-en, reference/xhprof/functions/xhprof-disable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xhprof_disable

Stops xhprof profiler

# Description

    array xhprof_disable()

Stops the profiler, and returns xhprof data from the run.

# Parameters

# Return Values

An `array` of xhprof data, from the run. Returns `null` if profiling is not enabled.

# Examples

<div class="example">

<div class="title">

`xhprof_disable` example

</div>

```
<?php
xhprof_enable();

$foo = strlen("foo bar");

$xhprof_data = xhprof_disable();

print_r($xhprof_data);
?>

   
```

    Array
    (
        [main()==>strlen] => Array
            (
                [ct] => 1
                [wt] => 279
            )

        [main()==>xhprof_disable] => Array
            (
                [ct] => 1
                [wt] => 9
            )

        [main()] => Array
            (
                [ct] => 1
                [wt] => 610
            )

    )

       

</div>
