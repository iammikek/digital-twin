<!-- Source: PHP Documentation, php/doc-en, reference/mhash/functions/mhash-get-hash-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mhash_get_hash_name

Gets the name of the specified hash

# Description

    string mhash_get_hash_name(int $algo)

Gets the name of the specified `algo`.

# Parameters

`algo`  
The hash ID. One of the `MHASH_hashname` constants.

# Return Values

Returns the name of the hash or `false`, if the hash does not exist.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | This function has been deprecated. Use the [`hash_*()` functions](#ref.hash) instead. |

# Examples

<div class="example">

<div class="title">

`mhash_get_hash_name` Example

</div>

```
<?php

echo mhash_get_hash_name(MHASH_MD5); // MD5

?>

    
```

</div>
