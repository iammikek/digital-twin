<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wstopsig.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wstopsig

Returns the signal which caused the child to stop

# Description

    int pcntl_wstopsig(int $status)

Returns the number of the signal which caused the child to stop. This function is only useful if `pcntl_wifstopped` returned `true`.

# Parameters

`status`  

# Return Values

Returns the signal number. If the functionality is not supported by the OS, `false` is returned.

# See Also

`pcntl_waitpid`, `pcntl_wifstopped`
