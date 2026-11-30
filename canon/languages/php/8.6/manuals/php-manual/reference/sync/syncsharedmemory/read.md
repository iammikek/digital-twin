<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsharedmemory/read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSharedMemory::read

Copy data from named shared memory

# Description

    SyncSharedMemory::read([int $start = 0], [int $length])

Copies data from named shared memory.

# Parameters

`start`  
The start/offset, in bytes, to begin reading.

> [!NOTE]
> If the value is negative, the starting position will begin at the specified number of bytes from the end of the shared memory segment.

`length`  
The number of bytes to read.

> [!NOTE]
> If unspecified, reading will stop at the end of the shared memory segment.
>
> If the value is negative, reading will stop the specified number of bytes from the end of the shared memory segment.

# Return Values

A string containing the data read from shared memory.

# Examples

<div class="example">

<div class="title">

`SyncSharedMemory::__construct` example

</div>

```
<?php
// You will probably need to protect shared memory with other synchronization objects.
// Shared memory goes away when the last reference to it disappears.
$mem = new SyncSharedMemory("AppReportName", 1024);
if ($mem->first())
{
    // Do first time initialization work here.
}

$result = $mem->write("report.txt");

$result = $mem->read(3, -4);
var_dump($result);
?>

   
```

    string(3) "ort"

       

</div>

# See Also

SyncSharedMemory::\_\_construct

SyncSharedMemory::first

SyncSharedMemory::write

SyncSharedMemory::read
