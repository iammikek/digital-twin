<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/realpath-cache-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

realpath_cache_get

Get realpath cache entries

# Description

    array realpath_cache_get()

Get the contents of the realpath cache.

# Parameters

# Return Values

Returns an array of realpath cache entries. The keys are original path entries, and the values are arrays of data items, containing the resolved path, expiration date, and other options kept in the cache.

# Examples

<div class="example">

<div class="title">

`realpath_cache_get` example

</div>

```
<?php
var_dump(realpath_cache_get());
?>

    
```

    array(2) {
      ["/test"]=>
      array(4) {
        ["key"]=>
        int(123456789)
        ["is_dir"]=>
        bool(true)
        ["realpath"]=>
        string(5) "/test"
        ["expires"]=>
        int(1260318939)
      }
      ["/test/test.php"]=>
      array(4) {
        ["key"]=>
        int(987654321)
        ["is_dir"]=>
        bool(false)
        ["realpath"]=>
        string(12) "/root/test.php"
        ["expires"]=>
        int(1260318939)
      }
    }

        

</div>

# See Also

`realpath_cache_size`
