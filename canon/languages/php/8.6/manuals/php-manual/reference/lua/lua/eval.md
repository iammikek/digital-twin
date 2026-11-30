<!-- Source: PHP Documentation, php/doc-en, reference/lua/lua/eval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Lua::eval

Evaluate a string as Lua code

# Description

    mixed Lua::eval(string $statements)

# Parameters

`statements`  

# Return Values

Returns result of evaled code, `null` for wrong arguments or `false` on other failure.

# Examples

<div class="example">

<div class="title">

`Lua::eval`example

</div>

```
<?php
$lua = new Lua();
$lua->eval(<<<CODE
    print(2);
CODE
);
?>

   
```

    2

       

</div>
