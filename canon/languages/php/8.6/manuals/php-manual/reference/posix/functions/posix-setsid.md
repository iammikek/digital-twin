<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setsid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setsid

Make the current process a session leader

# Description

    int posix_setsid()

Make the current process a session leader.

# Parameters

# Return Values

Returns the session id, or -1 on errors.

# See Also

The POSIX.1 and the setsid(2) manual page on the POSIX system for more information on process groups and job control.
