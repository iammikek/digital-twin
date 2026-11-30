<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsharedmemory/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSharedMemory::first

Check to see if the object is the first instance system-wide of named shared memory

# Description

    bool SyncSharedMemory::first()

Retrieves the system-wide first instance status of a `SyncSharedMemory` object.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`SyncSharedMemory::first` example

</div>

```
<?php
$mem = new SyncSharedMemory("AppReportName", 1024);
if ($mem->first())
{
    // Do first time initialization work here.
}

var_dump($mem->first());

$mem2 = new SyncSharedMemory("AppReportName", 1024);

var_dump($mem2->first());
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

SyncSharedMemory::write

SyncSharedMemory::read
