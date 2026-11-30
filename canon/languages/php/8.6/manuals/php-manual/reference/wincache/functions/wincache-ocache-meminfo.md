<!-- Source: PHP Documentation, php/doc-en, reference/wincache/functions/wincache-ocache-meminfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wincache_ocache_meminfo

Retrieves information about opcode cache memory usage

# Description

    array wincache_ocache_meminfo()

Retrieves information about memory usage by opcode cache.

# Parameters

# Return Values

Array of meta data about opcode cache memory usage

The array returned by this function contains the following elements:

- `memory_total` - amount of memory in bytes allocated for the opcode cache
- `memory_free` - amount of free memory in bytes available for the opcode cache
- `num_used_blks` - number of memory blocks used by the opcode cache
- `num_free_blks` - number of free memory blocks available for the opcode cache
- `memory_overhead` - amount of memory in bytes used for the opcode cache internal structures

# Examples

<div class="example">

<div class="title">

A `wincache_ocache_meminfo` example

</div>

```
<pre>
<?php
print_r(wincache_ocache_meminfo());
?>
</pre>


    
```

    Array
    (
        [memory_total] => 134217728
        [memory_free] => 112106972
        [num_used_blks] => 15469
        [num_free_blks] => 4
        [memory_overhead] => 247600
    )

        

</div>

# See Also

`wincache_fcache_fileinfo`, `wincache_fcache_meminfo`, `wincache_ocache_fileinfo`, `wincache_rplist_fileinfo`, `wincache_rplist_meminfo`, `wincache_refresh_if_changed`, `wincache_ucache_meminfo`, `wincache_ucache_info`, `wincache_scache_info`, `wincache_scache_meminfo`
