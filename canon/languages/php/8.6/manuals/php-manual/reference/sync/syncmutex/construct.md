<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncmutex/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncMutex::\_\_construct

Constructs a new SyncMutex object

# Description

    SyncMutex::__construct([string $name])

Constructs a named or unnamed countable mutex.

# Parameters

`name`  
The name of the mutex if this is a named mutex object.

> [!NOTE]
> If the name already exists, it must be able to be opened by the current user that the process is running as or an exception will be thrown with a meaningless error message.

# Return Values

The new `SyncMutex` object.

# Errors/Exceptions

An exception is thrown if the mutex cannot be created or opened.

# Examples

<div class="example">

<div class="title">

`SyncMutex::__construct` named mutex with lock timeout example

</div>

```
<?php
$mutex = new SyncMutex("UniqueName");

if (!$mutex->lock(3000))
{
    echo "Unable to lock mutex.";

    exit();
}

/* ... */

$mutex->unlock();
?>

   
```

</div>

<div class="example">

<div class="title">

`SyncMutex::__construct` unnamed mutex example

</div>

```
<?php
$mutex = new SyncMutex();

$mutex->lock();

/* ... */

$mutex->unlock();
?>

   
```

</div>

# See Also

SyncMutex::lock

SyncMutex::unlock
