<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setpgid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setpgid

Set process group id for job control

# Description

    bool posix_setpgid(int $process_id, int $process_group_id)

Let the process `process_id` join the process group `process_group_id`.

# Parameters

`process_id`  
The process id.

`process_group_id`  
The process group id.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a ValueError when `process_id` or `process_group_id` is lower than zero or greater than what the platform supports. |

# See Also

See POSIX.1 and the setsid(2) manual page on the POSIX system for more information on process groups and job control.
