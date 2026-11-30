<!-- Source: PHP Documentation, php/doc-en, reference/apcu/functions/apcu-fetch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apcu_fetch

Fetch a stored variable from the cache

# Description

    mixed apcu_fetch(mixed $key, [bool $success])

Fetches an entry from the cache.

# Parameters

`key`  
The `key` used to store the value (with `apcu_store`). If an array is passed then each element is fetched and returned.

`success`  
Set to `true` in success and `false` in failure.

# Return Values

The stored variable or array of variables on success; `false` on failure

# Changelog

| Version          | Description                        |
|------------------|------------------------------------|
| PECL apcu 3.0.17 | The `success` parameter was added. |

# Examples

<div class="example">

<div class="title">

A `apcu_fetch` example

</div>

```
<?php
$bar = 'BAR';
apcu_store('foo', $bar);
var_dump(apcu_fetch('foo'));
?>

   
```

    string(3) "BAR"

       

</div>

# See Also

apcu_store

apcu_delete

APCUIterator
