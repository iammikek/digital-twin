<!-- Source: PHP Documentation, php/doc-en, reference/memcache/functions/memcache-debug.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

memcache_debug

Turn debug output on/off

# Description

    bool memcache_debug(bool $on_off)

`memcache_debug` turns on debug output if parameter `on_off` is equal to `true` and turns off if it's `false`.

> [!NOTE]
> `memcache_debug` is accessible only if PHP was built with --enable-debug option and always returns `true` in this case. Otherwise, this function has no effect and always returns `false`.

# Parameters

`on_off`  
Turns debug output on if equals to `true`. Turns debug output off if equals to `false`.

# Return Values

Returns `true` if PHP was built with --enable-debug option, otherwise returns `false`.
