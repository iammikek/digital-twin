<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setuid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setuid

Set the UID of the current process

# Description

    bool posix_setuid(int $user_id)

Set the real user ID of the current process. This is a privileged function that needs appropriate privileges (usually root) on the system to be able to perform this function.

# Parameters

`user_id`  
The user id.

# Return Values

# Examples

<div class="example">

<div class="title">

`posix_setuid` example

</div>

This example will show the current user id and then set it to a different value.

```
<?php
echo posix_getuid()."\n"; //10001
echo posix_geteuid()."\n"; //10001
posix_setuid(10000);
echo posix_getuid()."\n"; //10000
echo posix_geteuid()."\n"; //10000
?>

    
```

</div>

# See Also

`posix_setgid`, `posix_seteuid`, `posix_getuid`, `posix_geteuid`
