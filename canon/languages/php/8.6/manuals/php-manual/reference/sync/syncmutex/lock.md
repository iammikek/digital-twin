<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncmutex/lock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncMutex::lock

Waits for an exclusive lock

# Description

    bool SyncMutex::lock([int $wait = -1])

Obtains an exclusive lock on a `SyncMutex` object. If the lock is already acquired, then this increments an internal counter.

# Parameters

`wait`  
The number of milliseconds to wait for the exclusive lock. A value of -1 is infinite.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncMutex::lock` example

</div>

```
<?php
$mutex = new SyncMutex("UniqueName");

if (!$mutex->lock(3000))
{
    echo "Unable to lock mutex.";

    exit();
}

/* ... */

$mutex->unlock();
?>

   
```

</div>

# See Also

SyncMutex::unlock
