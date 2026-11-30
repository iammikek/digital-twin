<!-- Source: PHP Documentation, php/doc-en, reference/lua/lua/assign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Lua::assign

Assign a PHP variable to Lua

# Description

    mixed Lua::assign(string $name, string $value)

# Parameters

`name`  

`value`  

# Return Values

Returns `$this` or `null` on failure.

# Examples

<div class="example">

<div class="title">

`Lua::assign`example

</div>

```
<?php
$lua = new Lua();
$lua->assign("php_var", array(1=>1, 2, 3)); //lua table index begin with 1
$lua->eval(<<<CODE
    print(php_var);
CODE
);
?>

   
```

    Array
     (
         [1] => 1
         [2] => 2
         [3] => 3
     )

       

</div>
