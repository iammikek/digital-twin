<!-- Source: PHP Documentation, php/doc-en, reference/shmop/functions/shmop-write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shmop_write

Write data into shared memory block

# Description

    int shmop_write(Shmop $shmop, string $data, int $offset)

`shmop_write` will write a string into shared memory block.

# Parameters

`shmop`  
The shared memory block identifier created by `shmop_open`

`data`  
A string to write into shared memory block

`offset`  
Specifies where to start writing data inside the shared memory segment. The offset must be greater than or equal to zero and less than or equal to the actual size of the shared memory segment.

# Return Values

The size of the written `data`.

# Errors/Exceptions

If `offset` is out of range, a ValueError is thrown. If the shared memory segment was opened read-only, an Error is thrown.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Prior to PHP 8.0.0, `false` was returned on failure. |
| 8.0.0 | `shmop` expects a `Shmop` instance now; previously, a `resource` was expected. |

# Examples

<div class="example">

<div class="title">

Writing to shared memory block

</div>

```
<?php
$shm_bytes_written = shmop_write($shm_id, $my_string, 0);
?>

   
```

</div>

This example will write data inside `$my_string` into shared memory block, `$shm_bytes_written` will contain the number of bytes written.

# See Also

shmop_read
