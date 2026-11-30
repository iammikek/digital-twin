<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsharedmemory/size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSharedMemory::size

Returns the size of the named shared memory

# Description

    int SyncSharedMemory::size()

Retrieves the shared memory size of a `SyncSharedMemory` object.

# Parameters

# Return Values

An integer containing the size of the shared memory. This will be the same size that was passed to the constructor.

# Examples

<div class="example">

<div class="title">

`SyncSharedMemory::size` example

</div>

```
<?php
$mem = new SyncSharedMemory("AppReportName", 1024);
var_dump($mem->size());
?>

   
```

    int(1024)

       

</div>

# See Also

SyncSharedMemory::\_\_construct

SyncSharedMemory::write

SyncSharedMemory::read
