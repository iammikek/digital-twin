<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncreaderwriter/writelock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncReaderWriter::writelock

Waits for an exclusive write lock

# Description

    bool SyncReaderWriter::writelock([int $wait = -1])

Obtains an exclusive write lock on a `SyncReaderWriter` object.

# Parameters

`wait`  
The number of milliseconds to wait for a lock. A value of -1 is infinite.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncReaderWriter::writelock` example

</div>

```
<?php
$readwrite = new SyncReaderWriter("FileCacheLock");
$readwrite->writelock();
/* ... */
$readwrite->writeunlock();
?>

   
```

</div>

# See Also

SyncReaderWriter::writeunlock
