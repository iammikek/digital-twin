<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-kill.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_kill

Send a signal to a process

# Description

    bool posix_kill(int $process_id, int $signal)

Send the signal `signal` to the process with the process identifier `process_id`.

# Parameters

`process_id`  
The process identifier.

`signal`  
One of the [PCNTL signals constants](#pcntl.constants).

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a ValueError when `process_id` is lower or greater than what the platform supports (signed integer or long range). |

# See Also

The kill(2) manual page of the POSIX system, which contains additional information about negative process identifiers, the special pid 0, the special pid -1, and the signal number 0.
