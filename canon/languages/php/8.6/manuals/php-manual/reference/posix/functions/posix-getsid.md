<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getsid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getsid

Get the current sid of the process

# Description

    int posix_getsid(int $process_id)

Return the session id of the process `process_id`. The session id of a process is the process group id of the session leader.

# Parameters

`process_id`  
The process identifier. If set to 0, the current process is assumed. If an invalid `process_id` is specified, then `false` is returned and an error is set which can be checked with `posix_get_last_error`.

# Return Values

Returns the identifier, as an `int`, .

# Examples

<div class="example">

<div class="title">

Example use of `posix_getsid`

</div>

```
<?php
$pid = posix_getpid();
echo posix_getsid($pid); //8805
?>

    
```

</div>

# See Also

`posix_getpgid`, `posix_setsid`, POSIX man page GETSID(2)
