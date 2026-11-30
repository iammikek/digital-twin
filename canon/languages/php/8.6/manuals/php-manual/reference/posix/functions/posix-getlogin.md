<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getlogin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getlogin

Return login name

# Description

    string posix_getlogin()

Returns the login name of the user owning the current process.

# Parameters

# Return Values

Returns the login name of the user, as a `string`, .

# Examples

<div class="example">

<div class="title">

Example use of `posix_getlogin`

</div>

```
<?php
echo posix_getlogin(); //apache
?>

    
```

</div>

# See Also

`posix_getpwnam`, POSIX man page GETLOGIN(3)
