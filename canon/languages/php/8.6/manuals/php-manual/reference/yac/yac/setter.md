<!-- Source: PHP Documentation, php/doc-en, reference/yac/yac/setter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yac::\_\_set

Store a value using property syntax

# Description

    mixed Yac::__set(string $key, mixed $value)

Stores a value in the cache, invoked when writing a property of a `Yac` instance: `$yac->foo = "bar"` is equivalent to `$yac->set("foo", "bar")`, with no ttl.

# Parameters

`key`  
The property name, used as the cache key.

`value`  
The value to store. Every PHP type except `resource` can be stored.

# Return Values

Returns the stored value.

# Examples

<div class="example">

<div class="title">

Yac::\_\_set example

</div>

```
<?php
$yac = new Yac();

$yac->foo = "bar";          // stored without a ttl
var_dump($yac->get("foo")); // string(3) "bar"
?>

   
```

</div>

# See Also

Yac::set, Yac::\_\_get
