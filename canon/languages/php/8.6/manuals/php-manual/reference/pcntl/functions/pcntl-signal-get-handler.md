<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-signal-get-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_signal_get_handler

Get the current handler for specified signal

# Description

    callable pcntl_signal_get_handler(int $signal)

The `pcntl_signal_get_handler` function will get the current handler for the specified `signal`.

# Parameters

`signal`  
The signal number.

# Return Values

This function may return an integer value that refers to `SIG_DFL` or `SIG_IGN`. If a custom handler has been set, that `callable` is returned.

# Changelog

| Version | Description                                |
|---------|--------------------------------------------|
| 7.1.0   | `pcntl_signal_get_handler` has been added. |

# Examples

<div class="example">

<div class="title">

`pcntl_signal_get_handler` example

</div>

```
<?php
var_dump(pcntl_signal_get_handler(SIGUSR1)); // Outputs: int(0)

function pcntl_test($signo) {}
pcntl_signal(SIGUSR1, 'pcntl_test');
var_dump(pcntl_signal_get_handler(SIGUSR1)); // Outputs: string(10) "pcntl_test"

pcntl_signal(SIGUSR1, SIG_DFL);
var_dump(pcntl_signal_get_handler(SIGUSR1)); // Outputs: int(0)

pcntl_signal(SIGUSR1, SIG_IGN);
var_dump(pcntl_signal_get_handler(SIGUSR1)); // Outputs: int(1)
?>

    
```

</div>

# See Also

pcntl_signal
