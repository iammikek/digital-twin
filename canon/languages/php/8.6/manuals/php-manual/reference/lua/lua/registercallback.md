<!-- Source: PHP Documentation, php/doc-en, reference/lua/lua/registercallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Lua::registerCallback

Register a PHP function to Lua

# Description

    mixed Lua::registerCallback(string $name, callable $function)

Register a PHP function to Lua as a function named "\$name"

# Parameters

`name`  

`function`  
A valid PHP function callback

# Return Values

Returns `$this`, `null` for wrong arguments or `false` on other failure.

# Examples

<div class="example">

<div class="title">

`Lua::registerCallback`example

</div>

```
<?php
$lua = new Lua();
$lua->registerCallback("echo", "var_dump");
$lua->eval(<<<CODE
    echo({1, 2, 3});
CODE
);
?>

   
```

    array(3) {
      [1]=>
      float(1)
      [2]=>
      float(2)
      [3]=>
      float(3)
    }

       

</div>
