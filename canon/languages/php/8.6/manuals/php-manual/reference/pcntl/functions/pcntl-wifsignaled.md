<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-wifsignaled.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_wifsignaled

Checks whether the status code represents a termination due to a signal

# Description

    bool pcntl_wifsignaled(int $status)

Checks whether the child process exited because of a signal which was not caught.

# Parameters

`status`  

# Return Values

Returns `true` if the child process exited because of a signal which was not caught, `false` otherwise.

# See Also

`pcntl_waitpid`, `pcntl_signal`
