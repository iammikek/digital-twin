<!-- Source: PHP Documentation, php/doc-en, reference/scoutapm/functions/scoutapm-get-calls.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

scoutapm_get_calls

Returns a list of instrumented calls that have occurred

# Description

    array scoutapm_get_calls()

Returns a list of any instrumented function calls since `scoutapm_get_calls` was last called. The list is cleared each time the function is called.

# Parameters

# Return Values

`scoutapm_get_calls` returns an array containing a list of all recorded calls to instrumented function calls.

# Examples

<div class="example">

<div class="title">

Fetch instrumented calls

</div>

```
<?php

file_get_contents('a.txt');
file_get_contents('b.txt');

print_r(scoutapm_get_calls());
?>

   
```

        
    Array
    (
        [0] => Array
            (
                [function] => file_get_contents
                [entered] => 1576839727.7934
                [exited] => 1576839727.7935
                [time_taken] => 2.7894973754883E-5
                [argv] => Array
                    (
                        [0] => a.txt
                    )

            )

        [1] => Array
            (
                [function] => file_get_contents
                [entered] => 1576839727.7935
                [exited] => 1576839727.7935
                [time_taken] => 7.8678131103516E-6
                [argv] => Array
                    (
                        [0] => b.txt
                    )

            )

    )

       

</div>
