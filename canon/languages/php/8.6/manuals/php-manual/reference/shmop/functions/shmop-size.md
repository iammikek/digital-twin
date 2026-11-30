<!-- Source: PHP Documentation, php/doc-en, reference/shmop/functions/shmop-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shmop_size

Get size of shared memory block

# Description

    int shmop_size(Shmop $shmop)

`shmop_size` is used to get the size, in bytes of the shared memory block.

# Parameters

`shmop`  
The shared memory block identifier created by `shmop_open`

# Return Values

Returns an int, which represents the number of bytes the shared memory block occupies.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `shmop` expects a `Shmop` instance now; previously, a `resource` was expected. |

# Examples

<div class="example">

<div class="title">

Getting the size of the shared memory block

</div>

```
<?php
$shm_size = shmop_size($shm_id);
?>

   
```

</div>

This example will put the size of shared memory block identified by `$shm_id` into `$shm_size`.
