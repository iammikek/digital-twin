<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/memory-get-peak-usage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

memory_get_peak_usage

Returns the peak of memory allocated by PHP

# Description

    int memory_get_peak_usage([bool $real_usage = false])

Returns the peak of memory, in bytes, that's been allocated to your PHP script.

# Parameters

`real_usage`  
Set this to `true` to get the real size of memory allocated from system. If not set or `false` only the memory used by `emalloc()` is reported.

# Return Values

Returns the memory peak in bytes.

# See Also

`memory_get_usage`, `memory_reset_peak_usage`, [memory_limit](#ini.memory-limit)
