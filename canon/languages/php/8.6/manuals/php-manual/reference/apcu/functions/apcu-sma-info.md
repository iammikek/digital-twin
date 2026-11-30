<!-- Source: PHP Documentation, php/doc-en, reference/apcu/functions/apcu-sma-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apcu_sma_info

Retrieves APCu Shared Memory Allocation information

# Description

    array apcu_sma_info([bool $limited = false])

Retrieves APCu Shared Memory Allocation information.

# Parameters

`limited`  
When set to `false` (default) `apcu_sma_info` will return a detailed information about each segment.

# Return Values

Array of Shared Memory Allocation data; `false` on failure.

# Examples

<div class="example">

<div class="title">

A `apcu_sma_info` example

</div>

```
<?php
print_r(apcu_sma_info());
?>

   
```

    Array
    (
        [num_seg] => 1
        [seg_size] => 31457280
        [avail_mem] => 31448408
        [block_lists] => Array
            (
                [0] => Array
                    (
                        [0] => Array
                            (
                                [size] => 31448408
                                [offset] => 8864
                            )

                    )

            )

    )

       

</div>

# See Also

APCu configuration directives
