<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getpgid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getpgid

Get process group id for job control

# Description

    int posix_getpgid(int $process_id)

Returns the process group identifier of the process `process_id`.

# Parameters

`process_id`  
The process id.

# Return Values

Returns the identifier, as an `int`.

# Examples

<div class="example">

<div class="title">

Example use of `posix_getpgid`

</div>

```
<?php
$pid = posix_getppid();
echo posix_getpgid($pid); //35
?>

    
```

</div>

# Notes

> [!NOTE]
> This is a not POSIX function, but is common on BSD and System V systems. If the system does not support this function, then it will not be included at compile time. This may be checked with `function_exists`.

# See Also

`posix_getppid`, man page SETPGID(2)
