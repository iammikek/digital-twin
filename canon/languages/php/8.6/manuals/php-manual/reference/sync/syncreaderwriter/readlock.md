<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncreaderwriter/readlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncReaderWriter::readlock

Waits for a read lock

# Description

    bool SyncReaderWriter::readlock([int $wait = -1])

Obtains a read lock on a `SyncReaderWriter` object.

# Parameters

`wait`  
The number of milliseconds to wait for a lock. A value of -1 is infinite.

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncReaderWriter::readlock` example

</div>

```
<?php
$readwrite = new SyncReaderWriter("FileCacheLock");
$readwrite->readlock();
/* ... */
$readwrite->readunlock();
?>

   
```

</div>

# See Also

SyncReaderWriter::readunlock
