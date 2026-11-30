<!-- Source: PHP Documentation, php/doc-en, reference/yac/yac/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yac::set

Store a value into the cache

# Description

    bool Yac::set(string $key, mixed $value, [int $ttl = 0])

    bool Yac::set(array $values, [int $ttl = 0])

Stores a value in the cache. If the key already exists, the existing entry is overwritten, regardless of whether it has expired.

# Parameters

`key`  
A `string` key, or an `array` of `key => value` pairs to store in one call.

`value`  
The value to store. Every PHP type except `resource` can be stored. Only used in the single-key form; when `key` is an array, this argument is instead the optional `ttl`.

`ttl`  
Time to live in seconds. `0` means the entry never expires by time.

# Return Values

Returns `true` on success, `false` on failure.

# Examples

<div class="example">

<div class="title">

Yac::set example

</div>

```
<?php
$yac = new Yac();

$yac->set("foo", "bar");                    // store a single value
$yac->set("foo", "baz");                    // overwrite the existing entry
?>

   
```

</div>

<div class="example">

<div class="title">

Setting an entry with a TTL

</div>

```
<?php
$yac = new Yac();

// ttl in seconds: the entry expires after 5 seconds
$yac->set("short-lived", "value", 5);
sleep(6);
var_dump($yac->get("short-lived"));        // bool(false): expired
?>

   
```

</div>

<div class="example">

<div class="title">

Setting multiple entries at once

</div>

```
<?php
$yac = new Yac();

// store several key => value pairs with one call
$yac->set(array("a" => 1, "b" => 2));
?>

   
```

</div>

# See Also

Yac::add, Yac::get, Yac::\_\_set
