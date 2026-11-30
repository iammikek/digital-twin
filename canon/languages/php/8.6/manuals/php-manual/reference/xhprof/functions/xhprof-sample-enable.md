<!-- Source: PHP Documentation, php/doc-en, reference/xhprof/functions/xhprof-sample-enable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xhprof_sample_enable

Start XHProf profiling in sampling mode

# Description

    void xhprof_sample_enable()

Starts profiling in sample mode, which is a lighter weight version of `xhprof_enable`. The sampling interval is 0.1 seconds, and samples record the full function call stack. The main use case is when lower overhead is required when doing performance monitoring and diagnostics.

# Parameters

# Return Values

`null`

# See Also

xhprof_sample_disable

xhprof_enable

memory_get_usage

getrusage
