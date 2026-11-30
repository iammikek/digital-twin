<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncreaderwriter/readunlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncReaderWriter::readunlock

Releases a read lock

# Description

    bool SyncReaderWriter::readunlock()

Releases a read lock on a `SyncReaderWriter` object.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncReaderWriter::readunlock` example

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

SyncReaderWriter::readlock
