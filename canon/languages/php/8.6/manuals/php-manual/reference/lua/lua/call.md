<!-- Source: PHP Documentation, php/doc-en, reference/lua/lua/call.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Lua::call

Lua::\_\_call

Call Lua functions

# Description

    mixed Lua::call(callable $lua_func, [array $args], [int $use_self = 0])

    mixed Lua::__call(callable $lua_func, [array $args], [int $use_self = 0])

# Parameters

`lua_func`  
Function name in lua

`args`  
Arguments passed to the Lua function

`use_self`  
Whether to use `self`

# Return Values

Returns result of the called function, `null` for wrong arguments or `false` on other failure.

# Examples

<div class="example">

<div class="title">

`Lua::call`example

</div>

```
<?php
$lua = new Lua();
$lua->eval(<<<CODE
    function dummy(foo, bar)
        print(foo, ",", bar)
    end
CODE
);
$lua->call("dummy", array("Lua", "geiliable\n"));
$lua->dummy("Lua", "geiliable"); // __call()
var_dump($lua->call(array("table", "concat"), array(array(1=>1, 2=>2, 3=>3), "-")));
?>

   
```

    Lua,geiliable
    Lua,geiliable
    string(5) "1-2-3"

       

</div>

# See Also

\_\_call()
