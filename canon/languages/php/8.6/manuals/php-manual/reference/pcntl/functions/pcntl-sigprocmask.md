<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-sigprocmask.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_sigprocmask

Sets and retrieves blocked signals

# Description

    bool pcntl_sigprocmask(int $mode, array $signals, [array $old_signals = null])

The `pcntl_sigprocmask` function adds, removes or sets blocked signals, depending on the `mode` parameter.

# Parameters

`mode`  
Sets the behavior of `pcntl_sigprocmask`. Possible values: `SIG_BLOCK`: Add the signals to the currently blocked signals., `SIG_UNBLOCK`: Remove the signals from the currently blocked signals., `SIG_SETMASK`: Replace the currently blocked signals by the given list of signals.

`signals`  
List of signals.

`old_signals`  
The `old_signals` parameter is set to an array containing the list of the previously blocked signals.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | A ValueError is thrown if `signals` is empty, unless `mode` is `SIG_SETMASK`. |
| 8.4.0 | A TypeError is thrown if `signals` value is not an `int`. |
| 8.4.0 | A ValueError is thrown if `signals` value is invalid. |
| 8.4.0 | A ValueError is thrown if `mode` value is not `SIG_BLOCK`, `SIG_UNBLOCK` or `SIG_SETMASK`. |

# Examples

<div class="example">

<div class="title">

`pcntl_sigprocmask` example

</div>

```
<?php
pcntl_sigprocmask(SIG_BLOCK, array(SIGHUP));
$oldset = array();
pcntl_sigprocmask(SIG_UNBLOCK, array(SIGHUP), $oldset);
?>

    
```

</div>

# See Also

pcntl_sigwaitinfo

pcntl_sigtimedwait
