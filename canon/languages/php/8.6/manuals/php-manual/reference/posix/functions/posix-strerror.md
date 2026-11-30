<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-strerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_strerror

Retrieve the system error message associated with the given errno

# Description

    string posix_strerror(int $error_code)

Returns the POSIX system error message associated with the given `error_code`. You may get the `error_code` parameter by calling `posix_get_last_error`.

# Parameters

`error_code`  
A POSIX error number, returned by `posix_get_last_error`. If set to 0, then the string "Success" is returned.

# Return Values

Returns the error message, as a string.

# Examples

<div class="example">

<div class="title">

`posix_strerror` example

</div>

This example will attempt to kill a process which does not exist, then will print out the corresponding error message.

```
<?php
posix_kill(50,SIGKILL);
echo posix_strerror(posix_get_last_error())."\n";
?>

    
```

    No such process

        

</div>

# See Also

`posix_get_last_error`
