<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-signal-dispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_signal_dispatch

Calls signal handlers for pending signals

# Description

    bool pcntl_signal_dispatch()

The `pcntl_signal_dispatch` function calls the signal handlers installed by `pcntl_signal` for each pending signal.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`pcntl_signal_dispatch` example

</div>

```
<?php
echo "Installing signal handler...\n";
pcntl_signal(SIGHUP,  function($signo) {
     echo "signal handler called\n";
});

echo "Generating signal SIGHUP to self...\n";
posix_kill(posix_getpid(), SIGHUP);

echo "Dispatching...\n";
pcntl_signal_dispatch();

echo "Done\n";

?>

    
```

    Installing signal handler...
    Generating signal SIGHUP to self...
    Dispatching...
    signal handler called
    Done

        

</div>

# See Also

`pcntl_signal`, `pcntl_sigprocmask`, `pcntl_sigwaitinfo`, `pcntl_sigtimedwait`
