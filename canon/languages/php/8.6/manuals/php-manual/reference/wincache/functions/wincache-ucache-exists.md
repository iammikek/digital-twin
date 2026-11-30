<!-- Source: PHP Documentation, php/doc-en, reference/wincache/functions/wincache-ucache-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wincache_ucache_exists

Checks if a variable exists in the user cache

# Description

    bool wincache_ucache_exists(string $key)

Checks if a variable with the `key` exists in the user cache or not.

# Parameters

`key`  
The `key` that was used to store the variable in the cache. `key` is case sensitive.

# Return Values

Returns `true` if variable with the `key` exitsts, otherwise returns `false`.

# Examples

<div class="example">

<div class="title">

Using `wincache_ucache_exists`

</div>

```
<?php
if (!wincache_ucache_exists('green'))
    wincache_ucache_set('green', 1);
var_dump(wincache_ucache_exists('green'));
?>

    
```

    bool(true)

        

</div>

# See Also

`wincache_ucache_set`, `wincache_ucache_add`, `wincache_ucache_get`, `wincache_ucache_clear`, `wincache_ucache_delete`, `wincache_ucache_meminfo`, `wincache_ucache_info`
