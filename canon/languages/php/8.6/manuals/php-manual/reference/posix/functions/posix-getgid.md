<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getgid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getgid

Return the real group ID of the current process

# Description

    int posix_getgid()

Return the numeric real group ID of the current process.

# Parameters

# Return Values

Returns the real group id, as an `int`.

# Examples

<div class="example">

<div class="title">

`posix_getgid` example

</div>

This example will print out the real group id, even once the effective group id has been changed.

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

`posix_getgrgid`, `posix_getegid`, `posix_setgid`, POSIX man page GETGID(2)
