<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/coroutine/call-user-func.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Coroutine::call_user_func

Call a callback given by the first parameter

# Description

    mixed Swoole\Coroutine::call_user_func(callable $callback, mixed $args)

Calls the `callback` given by the first parameter and passes the remaining parameters as arguments.

# Parameters

`callback`  
The `callable` to be called.

`args`  
Zero or more parameters to be passed to the callback.

# Return Values
