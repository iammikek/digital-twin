<!-- Source: PHP Documentation, php/doc-en, reference/wincache/functions/wincache-scache-meminfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wincache_scache_meminfo

Retrieves information about session cache memory usage

# Description

    array wincache_scache_meminfo()

Retrieves information about memory usage by session cache.

# Parameters

# Return Values

Array of meta data about session cache memory usage

The array returned by this function contains the following elements:

- `memory_total` - amount of memory in bytes allocated for the session cache
- `memory_free` - amount of free memory in bytes available for the session cache
- `num_used_blks` - number of memory blocks used by the session cache
- `num_free_blks` - number of free memory blocks available for the session cache
- `memory_overhead` - amount of memory in bytes used for the session cache internal structures

# Examples

<div class="example">

<div class="title">

A `wincache_scache_meminfo` example

</div>

```
<pre>
<?php
print_r(wincache_scache_meminfo());
?>
</pre>


    
```

    Array 
    ( 
        [memory_total] => 5242880 
        [memory_free] => 5215056 
        [num_used_blks] => 6 
        [num_free_blks] => 3 
        [memory_overhead] => 176
    ) 

        

</div>

# See Also

`wincache_fcache_fileinfo`, `wincache_fcache_meminfo`, `wincache_ocache_fileinfo`, `wincache_rplist_fileinfo`, `wincache_rplist_meminfo`, `wincache_refresh_if_changed`, `wincache_ucache_info`, `wincache_scache_info`
