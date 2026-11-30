<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wtermsig.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wtermsig

Returns the signal which caused the child to terminate

# Description

    int pcntl_wtermsig(int $status)

Returns the number of the signal that caused the child process to terminate. This function is only useful if `pcntl_wifsignaled` returned `true`.

# Parameters

`status`  

# Return Values

Returns the signal number. If the functionality is not supported by the OS, `false` is returned.

# See Also

`pcntl_waitpid`, `pcntl_signal`, `pcntl_wifsignaled`
