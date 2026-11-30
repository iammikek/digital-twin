<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setgid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setgid

Set the GID of the current process

# Description

    bool posix_setgid(int $group_id)

Set the real group ID of the current process. This is a privileged function and needs appropriate privileges (usually root) on the system to be able to perform this function. The appropriate order of function calls is `posix_setgid` first, `posix_setuid` last.

> [!NOTE]
> If the caller is a super user, this will also set the effective group id.

# Parameters

`group_id`  
The group id.

# Return Values

# Examples

<div class="example">

<div class="title">

`posix_setgid` example

</div>

This example will print out the effective group id, once it is changed.

```
<?php
echo 'My real group id is '.posix_getgid(); //20
posix_setgid(40);
echo 'My real group id is '.posix_getgid(); //40
echo 'My effective group id is '.posix_getegid(); //40
?>

    
```

</div>

# See Also

`posix_getgrgid`, `posix_getgid`
