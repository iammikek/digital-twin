<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/luasandbox/enableprofiler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaSandbox::enableProfiler

Enable the profiler.

# Description

    bool LuaSandbox::enableProfiler([float $period = 0.02])

Enables the profiler. Profiling will begin when Lua code is entered.

The profiler periodically samples the Lua environment to record the running function. Testing indicates that at least on Linux, setting a period less than 1ms will lead to a high overrun count but no performance problems.

# Parameters

`period`  
Sampling period in seconds.

# Return Values

Returns a boolean indicating whether the profiler is enabled.

# See Also

LuaSandbox::disableProfiler

LuaSandbox::getProfilerFunctionReport
