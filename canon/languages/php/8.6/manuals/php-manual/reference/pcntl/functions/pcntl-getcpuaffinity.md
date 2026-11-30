<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-getcpuaffinity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_getcpuaffinity

Get the cpu affinity of a process

# Description

    array pcntl_getcpuaffinity([int $process_id = null])

Retrieve the cpu affinity of the `process_id`.

# Parameters

`process_id`  
If `null`, the current process ID is used.

# Return Values

Returns the cpu affinity mask of the process, .

# Errors/Exceptions

A `ValueError` is thrown when `process_id` is an invalid process id or the cpu mask had failed to be created.

If `process_id` is a process for which the current user has no allowed permission, a `E_WARNING` is emitted.

# See Also

pcntl_setcpuaffinity
