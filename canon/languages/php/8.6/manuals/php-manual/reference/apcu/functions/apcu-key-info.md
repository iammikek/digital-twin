<!-- Source: PHP Documentation, php/doc-en, reference/apcu/functions/apcu-key-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apcu_key_info

Get detailed information about the cache key

# Description

    array apcu_key_info(string $key)

Get detailed information about the cache key

# Parameters

`key`  
The key to retrieve information for.

# Return Values

An array containing the detailed information about the cache key, or `null` if the key does not exist.

# Examples

<div class="example">

<div class="title">

A `apcu_key_info` example

</div>

```
<?php
apcu_add('a','b');
var_dump(apcu_key_info('a'));
?>

   
```

    array(7) {
      ["hits"]=>
      int(0)
      ["access_time"]=>
      int(1606701783)
      ["mtime"]=>
      int(1606701783)
      ["creation_time"]=>
      int(1606701783)
      ["deletion_time"]=>
      int(0)
      ["ttl"]=>
      int(0)
      ["refs"]=>
      int(0)
    }

       

</div>

# See Also

apcu_store

apcu_fetch

apcu_delete
