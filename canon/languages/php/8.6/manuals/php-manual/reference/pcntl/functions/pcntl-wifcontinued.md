<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wifcontinued.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wifcontinued

Checks whether the child process has continued from a job control stop

# Description

    bool pcntl_wifcontinued(int $status)

Checks whether the child process which caused the return of `pcntl_waitpid` has continued from a job control stop. This function is only useful if the call to `pcntl_waitpid` was done using the `WCONTINUED` option.

# Parameters

`status`  

# Return Values

Returns `true` if the child process which caused the return of `pcntl_waitpid` has continued from a job control stop, `false` otherwise.

# See Also

pcntl_waitpid

pcntl_wifstopped

pcntl_wifexited

pcntl_wifsignaled
