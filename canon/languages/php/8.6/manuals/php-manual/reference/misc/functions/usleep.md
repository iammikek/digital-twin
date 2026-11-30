<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/usleep.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

usleep

Delay execution in microseconds

# Description

    void usleep(int $microseconds)

Delays program execution for the given number of microseconds.

# Parameters

`microseconds`  
Halt time in microseconds. A microsecond is one millionth of a second.

> [!NOTE]
> Values larger than `1000000` (i.e. sleeping for more than a second) may not be supported by the operating system. Use `sleep` instead.

> [!NOTE]
> The sleep may be lengthened slightly (i.e. may be longer than `microseconds`) by any system activity or by the time spent processing the call or by the granularity of system timers.

# Return Values

# Examples

<div class="example">

<div class="title">

`usleep` example

</div>

```
<?php

// Current time
echo (new DateTime('now'))->format('H:i:s.v'), "\n";

// wait for 2 milliseconds
usleep(2000);

// back!
echo (new DateTime('now'))->format('H:i:s.v'), "\n";

// wait for 30 milliseconds
usleep(30000);

// back again!
echo (new DateTime('now'))->format('H:i:s.v'), "\n";

?>

    
```

    11:13:28.005
    11:13:28.007
    11:13:28.037

        

</div>

# See Also

`sleep`, `time_nanosleep`, `time_sleep_until`, `set_time_limit`
