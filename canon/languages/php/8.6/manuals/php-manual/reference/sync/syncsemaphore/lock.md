<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsemaphore/lock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSemaphore::lock

Decreases the count of the semaphore or waits

# Description

    bool SyncSemaphore::lock([int $wait = -1])

Decreases the count of a `SyncSemaphore` object or waits until the semaphore becomes non-zero.

# Parameters

`wait`  
The number of milliseconds to wait for the semaphore. A value of -1 is infinite.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncSemaphore::lock` example

</div>

```
<?php
$semaphore = new SyncSemaphore("LimitedResource_2clients", 2);

if (!$semaphore->lock(3000))
{
    echo "Unable to lock semaphore.";

    exit();
}

/* ... */

$semaphore->unlock();
?>

   
```

</div>

# See Also

SyncSemaphore::unlock
