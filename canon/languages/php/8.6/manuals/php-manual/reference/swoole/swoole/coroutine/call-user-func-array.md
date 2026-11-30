<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/coroutine/call-user-func-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Coroutine::call_user_func_array

Call a callback with an array of parameters

# Description

    mixed Swoole\Coroutine::call_user_func_array(callable $callback, array $param_array)

Calls the callback given by the first parameter with the parameters in param_array.

# Parameters

`callback`  
The `callable` to be called.

`param_array`  
Zero or more parameters in the array to be passed to the callback.

# Return Values
