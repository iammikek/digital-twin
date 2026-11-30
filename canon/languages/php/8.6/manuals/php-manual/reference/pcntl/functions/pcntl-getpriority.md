<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-getpriority.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_getpriority

Get the priority of any process

# Description

    int pcntl_getpriority([int $process_id = null], [int $mode = PRIO_PROCESS])

`pcntl_getpriority` gets the priority of `process_id`. Because priority levels can differ between system types and kernel versions, please see your system's getpriority(2) man page for specific details.

# Parameters

`process_id`  
If `null`, the process id of the current process is used.

`mode`  
One of `PRIO_PGRP`, `PRIO_USER`, `PRIO_PROCESS`, `PRIO_DARWIN_BG` or `PRIO_DARWIN_THREAD`.

# Return Values

`pcntl_getpriority` returns the priority of the process or `false` on error. A lower numerical value causes more favorable scheduling.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `process_id` is nullable now. |

# See Also

`pcntl_setpriority`
