<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncsemaphore/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SyncSemaphore::\_\_construct

Constructs a new SyncSemaphore object

# Description

    SyncSemaphore::__construct([string $name], [int $initialval = 1], [bool $autounlock = true])

Constructs a named or unnamed semaphore.

# Parameters

`name`  
The name of the semaphore if this is a named semaphore object.

> [!NOTE]
> If the name already exists, it must be able to be opened by the current user that the process is running as or an exception will be thrown with a meaningless error message.

`initialval`  
The initial value of the semaphore. This is the number of locks that may be obtained.

`autounlock`  
Specifies whether or not to automatically unlock the semaphore at the conclusion of the PHP script.

> [!WARNING]
> If an object is: A named semaphore with an autounlock of `false`, the object is locked, and the PHP script concludes before the object is unlocked, then the underlying semaphore will end up in an inconsistent state.

# Return Values

The new `SyncSemaphore` object.

# Errors/Exceptions

An exception is thrown if the semaphore cannot be created or opened.

# Examples

<div class="example">

<div class="title">

`SyncSemaphore::__construct` example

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

SyncSemaphore::unlock
