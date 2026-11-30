<!-- Source: PHP Documentation, php/doc-en, reference/mhash/functions/mhash-get-block-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mhash_get_block_size

Gets the block size of the specified hash

# Description

    int mhash_get_block_size(int $algo)

Gets the size of a block of the specified `algo`.

# Parameters

`algo`  
The hash ID. One of the `MHASH_hashname` constants.

# Return Values

Returns the size in bytes or `false`, if the `algo` does not exist.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This function has been deprecated. Use the [`hash_*()` functions](#ref.hash) instead. |

# Examples

<div class="example">

<div class="title">

`mhash_get_block_size` Example

</div>

```
<?php

echo mhash_get_block_size(MHASH_MD5); // 16

?>

    
```

</div>
