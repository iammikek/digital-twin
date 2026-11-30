<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wifexited.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wifexited

Checks if status code represents a normal exit

# Description

    bool pcntl_wifexited(int $status)

Checks whether the child status code represents a normal exit.

# Parameters

`status`  

# Return Values

Returns `true` if the child status code represents a normal exit, `false` otherwise.

# See Also

`pcntl_waitpid`, `pcntl_wexitstatus`
