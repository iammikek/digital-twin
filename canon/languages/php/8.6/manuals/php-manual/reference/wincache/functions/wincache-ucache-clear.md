<!-- Source: PHP Documentation, php/doc-en, reference/wincache/functions/wincache-ucache-clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

wincache_ucache_clear

Deletes entire content of the user cache

# Description

    bool wincache_ucache_clear()

Clears/deletes all the values stored in the user cache.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

using `wincache_ucache_clear`

</div>

```
<?php
wincache_ucache_set('green', 1);
wincache_ucache_set('red', 2);
wincache_ucache_set('orange', 4);
wincache_ucache_set('blue', 8);
wincache_ucache_set('cyan', 16);
$array1 = array('green', 'red', 'orange', 'blue', 'cyan');
var_dump(wincache_ucache_get($array1));
var_dump(wincache_ucache_clear());
var_dump(wincache_ucache_get($array1));
?>

    
```

    array(5) { ["green"]=> int(1) 
               ["red"]=> int(2) 
               ["orange"]=> int(4) 
               ["blue"]=> int(8) 
               ["cyan"]=> int(16) } 
    bool(true) 
    bool(false) 

        

</div>

# See Also

`wincache_ucache_set`, `wincache_ucache_add`, `wincache_ucache_delete`, `wincache_ucache_get`, `wincache_ucache_exists`, `wincache_ucache_meminfo`, `wincache_ucache_info`
