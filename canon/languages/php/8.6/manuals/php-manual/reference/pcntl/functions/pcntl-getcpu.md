<!-- Source: PHP Documentation, php/doc-en, reference/pcntl/functions/pcntl-getcpu.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pcntl_getcpu

Get the CPU number on which the calling process last executed

# Description

    int pcntl_getcpu()

`pcntl_getcpu` returns the number of the CPU on which the calling process was last executed. This function uses the `sched_getcpu(3)` system call available on Linux.

# Parameters

# Return Values

Returns the CPU number as an `int`.

# See Also

pcntl_getcpuaffinity

pcntl_setcpuaffinity
