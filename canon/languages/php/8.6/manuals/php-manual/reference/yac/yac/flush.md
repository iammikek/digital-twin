<!-- Source: PHP Documentation, php/doc-en, reference/yac/yac/flush.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yac::flush

Flush the cache

# Description

    bool Yac::flush()

Removes all cached values. Because the cache is shared by every process of the same machine, this empties the cache globally; the key prefix given to Yac::\_\_construct does not limit what gets flushed.

# Parameters

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

Yac::flush example

</div>

```
<?php
$yac = new Yac();
$yac->set("foo", "bar");

$other = new Yac("app2_");
$other->set("baz", "qux");

// flush empties the whole cache: entries of every instance,
// regardless of the prefix used when they were stored
$yac->flush();

var_dump($yac->get("foo"));   // bool(false)
var_dump($other->get("baz")); // bool(false)
?>

   
```

</div>

# See Also

Yac::delete, Yac::info
