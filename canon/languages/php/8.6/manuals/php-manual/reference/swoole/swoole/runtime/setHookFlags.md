<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/runtime/setHookFlags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Runtime::setHookFlags

Set hook flags for coroutine

# Description

    bool Swoole\Runtime::setHookFlags(int $flags)

Sets the hook flags for coroutine support. This dynamically changes the hook flags at runtime.

# Parameters

`flags`  
Bitmask of flags specifying which functions to hook. Same flags as enableCoroutine.

# Return Values
