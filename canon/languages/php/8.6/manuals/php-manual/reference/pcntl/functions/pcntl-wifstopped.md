<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wifstopped.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wifstopped

Checks whether the child process is currently stopped

# Description

    bool pcntl_wifstopped(int $status)

Checks whether the child process which caused the return is currently stopped; this is only possible if the call to `pcntl_waitpid` was done using the option `WUNTRACED`.

# Parameters

`status`  

# Return Values

Returns `true` if the child process which caused the return is currently stopped, `false` otherwise.

# See Also

`pcntl_waitpid`
