<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/process/signal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Process::signal

Send signal to the child processes.

# Description

    void Swoole\Process::signal(string $signal_no, callable $callback)

# Parameters

`signal_no`  

`callback`  

# Return Values

If signal sent successfully, it returns TRUE, otherwise it returns FALSE.
