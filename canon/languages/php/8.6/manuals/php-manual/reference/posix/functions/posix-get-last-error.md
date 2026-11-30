<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-get-last-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_get_last_error

Retrieve the error number set by the last posix function that failed

# Description

    int posix_get_last_error()

Retrieve the error number set by the last posix function that failed. The system error message associated with the errno may be checked with `posix_strerror`.

# Parameters

# Return Values

Returns the errno (error number) set by the last posix function that failed. If no errors exist, 0 is returned.

# Examples

<div class="example">

<div class="title">

`posix_get_last_error` example

</div>

This example attempt to kill a bogus process id, which will set the last error. We will then print out the last errno.

```
<?php
posix_kill(999459,SIGKILL);
echo 'Your error returned was '.posix_get_last_error(); //Your error was ___
?>

    
```

</div>

# See Also

`posix_strerror`
