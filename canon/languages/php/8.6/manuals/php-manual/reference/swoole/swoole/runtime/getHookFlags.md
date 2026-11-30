<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/runtime/getHookFlags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Runtime::getHookFlags

Get current hook flags

# Description

    int Swoole\Runtime::getHookFlags()

Gets the current hook flags. Note that the returned flags might differ from what was set if some hooks failed.

# Parameters

This function has no parameters.

# Return Values

Returns the current hook flags as a bitmask.
