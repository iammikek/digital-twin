<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wexitstatus.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wexitstatus

Returns the return code of a terminated child

# Description

    int pcntl_wexitstatus(int $status)

Returns the return code of a terminated child. This function is only useful if `pcntl_wifexited` returned `true`.

# Parameters

`status`  

# Return Values

Returns the return code. If the functionality is not supported by the OS, `false` is returned.

# See Also

`pcntl_waitpid`, `pcntl_wifexited`
