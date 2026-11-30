<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setegid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setegid

Set the effective GID of the current process

# Description

    bool posix_setegid(int $group_id)

Set the effective group ID of the current process. This is a privileged function and needs appropriate privileges (usually root) on the system to be able to perform this function.

# Parameters

`group_id`  
The group id.

# Return Values

# Examples

<div class="example">

<div class="title">

`posix_setegid` example

</div>

This example will print out the effective group id, once changed.

```
<?php
echo 'My real group id is '.posix_getgid(); //20
posix_setegid(40);
echo 'My real group id is '.posix_getgid(); //20
echo 'My effective group id is '.posix_getegid(); //40
?>

    
```

</div>

# See Also

`posix_getgrgid`, `posix_getgid`, `posix_setgid`
