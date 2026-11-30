<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsemaphore/unlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSemaphore::unlock

Increases the count of the semaphore

# Description

    bool SyncSemaphore::unlock([int $prevcount])

Increases the count of a `SyncSemaphore` object.

# Parameters

`prevcount`  
Returns the previous count of the semaphore.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncSemaphore::unlock` example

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

SyncSemaphore::lock
