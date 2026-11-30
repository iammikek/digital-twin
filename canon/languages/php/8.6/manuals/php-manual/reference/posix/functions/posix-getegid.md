<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getegid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getegid

Return the effective group ID of the current process

# Description

    int posix_getegid()

Return the numeric effective group ID of the current process.

# Parameters

# Return Values

Returns an `int` of the effective group ID.

# Examples

<div class="example">

<div class="title">

`posix_getegid` example

</div>

This example will print out the effective group id, once it is changed with `posix_setegid`.

```
<?php
echo 'My real group id is '.posix_getgid(); //20
posix_setegid(40);
echo 'My real group id is '.posix_getgid(); //20
echo 'My effective group id is '.posix_getegid(); //40
?>

    
```

</div>

# Notes

`posix_getegid` is different than `posix_getgid` because effective group ID can be changed by a calling process using `posix_setegid`.

# See Also

`posix_getgrgid`, `posix_getgid`, `posix_setgid`
