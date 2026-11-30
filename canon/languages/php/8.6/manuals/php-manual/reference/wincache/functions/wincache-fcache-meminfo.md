<!-- Source: PHP Documentation, php/doc-en, reference/wincache/functions/wincache-fcache-meminfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wincache_fcache_meminfo

Retrieves information about file cache memory usage

# Description

    array wincache_fcache_meminfo()

Retrieves information about memory usage by file cache.

# Parameters

# Return Values

Array of meta data about file cache memory usage

The array returned by this function contains the following elements:

- `memory_total` - amount of memory in bytes allocated for the file cache
- `memory_free` - amount of free memory in bytes available for the file cache
- `num_used_blks` - number of memory blocks used by the file cache
- `num_free_blks` - number of free memory blocks available for the file cache
- `memory_overhead` - amount of memory in bytes used for the file cache internal structures

# Examples

<div class="example">

<div class="title">

A `wincache_fcache_meminfo` example

</div>

```
<pre>
<?php
print_r(wincache_fcache_meminfo());
?>
</pre>


    
```

    Array
    (
        [memory_total] => 134217728
        [memory_free] => 131339120
        [num_used_blks] => 361
        [num_free_blks] => 3
        [memory_overhead] => 5856
    )

        

</div>

# See Also

`wincache_fcache_fileinfo`, `wincache_ocache_fileinfo`, `wincache_ocache_meminfo`, `wincache_rplist_fileinfo`, `wincache_rplist_meminfo`, `wincache_refresh_if_changed`, `wincache_ucache_meminfo`, `wincache_ucache_info`, `wincache_scache_info`, `wincache_scache_meminfo`
