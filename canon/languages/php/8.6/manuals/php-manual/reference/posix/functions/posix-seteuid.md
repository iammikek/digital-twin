<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-seteuid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_seteuid

Set the effective UID of the current process

# Description

    bool posix_seteuid(int $user_id)

Set the effective user ID of the current process. This is a privileged function and needs appropriate privileges (usually root) on the system to be able to perform this function.

# Parameters

`user_id`  
The user id.

# Return Values

# See Also

`posix_geteuid`, `posix_setuid`, `posix_getuid`
