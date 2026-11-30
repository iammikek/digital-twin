<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/flock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::flock

Portable file locking

# Description

    bool SplFileObject::flock(int $operation, [int $wouldBlock = null])

Locks or unlocks the file in the same portable way as `flock`.

# Parameters

`operation`  
`operation` is one of the following:

- `LOCK_SH` to acquire a shared lock (reader).

- `LOCK_EX` to acquire an exclusive lock (writer).

- `LOCK_UN` to release a lock (shared or exclusive).

It is also possible to add `LOCK_NB` as a bitmask to one of the above operations, if `flock` should not block during the locking attempt.

`wouldBlock`  
Set to `true` if the lock would block (EWOULDBLOCK errno condition).

# Return Values

# Examples

<div class="example">

<div class="title">

SplFileObject::flock example

</div>

```
<?php
$file = new SplFileObject("/tmp/lock.txt", "w");
if ($file->flock(LOCK_EX)) { // do an exclusive lock
    $file->ftruncate(0);     // truncate file
    $file->fwrite("Write something here\n");
    $file->flock(LOCK_UN);   // release the lock    
} else {
    echo "Couldn't get the lock!";
}
?>

    
```

</div>

# See Also

`flock`
