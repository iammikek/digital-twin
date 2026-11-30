<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-initgroups.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_initgroups

Calculate the group access list

# Description

    bool posix_initgroups(string $username, int $group_id)

Calculates the group access list for the user specified in name.

# Parameters

`username`  
The user to calculate the list for.

`group_id`  
Typically the group number from the password file.

# Return Values

# See Also

The Unix manual page for initgroups(3).
