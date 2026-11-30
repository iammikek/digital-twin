<!-- Source: PHP Documentation, php/doc-en, reference/yac/yac/getter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yac::\_\_get

Retrieve a value using property syntax

# Description

    mixed Yac::__get(string $key)

Retrieves a value from the cache, invoked when reading a property of a `Yac` instance: `$yac->foo` is equivalent to `$yac->get("foo")`.

# Parameters

`key`  
The property name, used as the cache key.

# Return Values

The cached value on a hit, `null` when the key is not present in the cache.

> [!NOTE]
> Unlike Yac::get, property syntax cannot distinguish a stored `null` from a missing key, and only supports single keys.

# Examples

<div class="example">

<div class="title">

Yac::\_\_get example

</div>

```
<?php
$yac = new Yac();
$yac->set("foo", "bar");

var_dump($yac->foo);       // string(3) "bar"
var_dump($yac->missing);   // NULL
?>

   
```

</div>

# See Also

Yac::get, Yac::\_\_set
