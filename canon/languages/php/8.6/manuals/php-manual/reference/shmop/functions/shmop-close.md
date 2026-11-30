<!-- Source: PHP Documentation, php/doc-en, reference/shmop/functions/shmop-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shmop_close

Close shared memory block

# Description

    void shmop_close(Shmop $shmop)

`shmop_close` is used to close a shared memory block.

# Parameters

`shmop`  
The shared memory block resource created by `shmop_open`

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function has been deprecated, as this function has no effect anymore. |
| 8.0.0 | `shmop` expects a `Shmop` instance now; previously, a `resource` was expected. |

# Examples

<div class="example">

<div class="title">

Closing shared memory block

</div>

```
<?php
shmop_close($shm_id);
?>

   
```

</div>

This example will close shared memory block identified by `$shm_id`.

# See Also

shmop_open
