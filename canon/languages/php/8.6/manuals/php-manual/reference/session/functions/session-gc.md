<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-gc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_gc

Perform session data garbage collection

# Description

    int session_gc()

By default, PHP uses [session.gc_probability](#ini.session.gc-probability) to run the session garbage collector probabilistically on each request. There are some limitations with this approach:

Low traffic sites may not have their session data deleted within the preferred duration.

High traffic sites may have the garbage collector run too frequently, performing unnecessary extra work.

Garbage collection is performed on the user's request, and the user may experience a delay.

For production systems, it is recommended to disable the probability-based garbage collection by setting [session.gc_probability](#ini.session.gc-probability) to `0` and explicitly trigger the garbage collector periodically, for example by using "cron" on UNIX-like systems to run a script that calls `session_gc`.

> [!NOTE]
> When calling `session_gc` from a command-line php script, the [session.save_path](#ini.session.save-path) must be set to the same value as web requests, and the script must have access and delete permissions for the session files. This may be affected by the user the script runs as, and container or sandboxing features such as systemd's `PrivateTmp=` option.

# Parameters

# Return Values

`session_gc` returns the number of deleted session entries on success, .

> [!NOTE]
> Old session save handlers do not return the number of deleted session entries, but rather only a success/failure flag. If this is the case, `1` is returned regardless of how many session entries are actually deleted.

# Examples

<div class="example">

<div class="title">

`session_gc` example for task managers like cron

</div>

```
<?php
// Note: This script should be executed by the same user of web server process.

// Need active session to initialize session data storage access.
session_start();

// Executes GC immediately
session_gc();

// Clean up session ID created by session_start()
session_destroy();
?>

   
```

</div>

<div class="example">

<div class="title">

`session_gc` example for user accessible script

</div>

```
<?php
// Note: session_gc() is recommended to be used by a task manager script, but
// it may be used as follows.

// Used for last GC time check
$gc_time = '/tmp/php_session_last_gc';
$gc_period = 1800;

session_start();
// Execute GC only when GC period elapsed. 
// i.e. Calling session_gc() every request is waste of resources. 
if (file_exists($gc_time)) {
    if (filemtime($gc_time) < time() - $gc_period) {
        session_gc();
        touch($gc_time);
    }
} else {
    touch($gc_time);
}
?>

   
```

</div>

# See Also

session_start

session_destroy

session.gc_probability
