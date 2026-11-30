<!-- Source: PHP Documentation, php/doc-en, reference/shmop/functions/shmop-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shmop_delete

Delete shared memory block

# Description

    bool shmop_delete(Shmop $shmop)

`shmop_delete` marks a shared memory block for deletion. The block is only destroyed once every process has detached from it.

# Parameters

`shmop`  
The shared memory block resource created by `shmop_open`

# Return Values

# Errors/Exceptions

If the block cannot be marked for deletion, for example because the current user does not own it, an `E_WARNING` is emitted.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `shmop` expects a `Shmop` instance now; previously, a `resource` was expected. |

# Examples

<div class="example">

<div class="title">

Deleting shared memory block

</div>

```
<?php
shmop_delete($shm_id);
?>

   
```

</div>

This example will delete shared memory block identified by `$shm_id`.
