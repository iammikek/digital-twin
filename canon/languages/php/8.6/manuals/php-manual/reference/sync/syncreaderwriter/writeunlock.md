<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncreaderwriter/writeunlock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncReaderWriter::writeunlock

Releases a write lock

# Description

    bool SyncReaderWriter::writeunlock()

Releases a write lock on a `SyncReaderWriter` object.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncReaderWriter::writeunlock` example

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

SyncReaderWriter::writelock
