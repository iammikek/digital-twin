<!-- Source: PHP Documentation, php/doc-en, reference/lua/luaclosure/invoke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaClosure::\_\_invoke

Invoke luaclosure

# Description

    void LuaClosure::__invoke(mixed $args)

# Parameters

`args`  

# Return Values

# Examples

<div class="example">

<div class="title">

`LuaClosure::__invoke`example

</div>

```
<?php
$lua = new Lua();
$closure = $lua->eval(<<<CODE
    return (function ()
        print("hello world")
    end)
CODE
);

$lua->call($closure);
$closure();
?>

   
```

    hello worldhello world

       

</div>
