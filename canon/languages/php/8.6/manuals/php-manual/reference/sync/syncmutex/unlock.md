<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncmutex/unlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncMutex::unlock

Unlocks the mutex

# Description

    bool SyncMutex::unlock([bool $all = false])

Decreases the internal counter of a `SyncMutex` object. When the internal counter reaches zero, the actual lock on the object is released.

# Parameters

`all`  
Specifies whether or not to set the internal counter to zero and therefore release the lock.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncMutex::unlock` example

</div>

```
<?php
$mutex = new SyncMutex("UniqueName");

$mutex->lock();

/* ... */

$mutex->unlock();
?>

   
```

</div>

# See Also

SyncMutex::lock
