<!-- Source: PHP Documentation, php/doc-en, reference/mhash/functions/mhash-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mhash_count

Gets the highest available hash ID

# Description

    int mhash_count()

Gets the highest available hash ID.

# Parameters

# Return Values

Returns the highest available hash ID. Hashes are numbered from 0 to this hash ID.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This function has been deprecated. Use the [`hash_*()` functions](#ref.hash) instead. |

# Examples

<div class="example">

<div class="title">

Traversing all hashes

</div>

```
<?php

$nr = mhash_count();

for ($i = 0; $i <= $nr; $i++) {
    echo sprintf("The blocksize of %s is %d\n",
        mhash_get_hash_name($i),
        mhash_get_block_size($i));
}
?>

    
```

</div>
