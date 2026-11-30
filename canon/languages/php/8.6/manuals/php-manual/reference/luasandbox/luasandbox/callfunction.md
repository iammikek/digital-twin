<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/luasandbox/callfunction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaSandbox::callFunction

Call a function in a Lua global variable

# Description

    array LuaSandbox::callFunction(string $name, mixed $args)

Calls a function in a Lua global variable.

If the name contains "." characters, the function is located via recursive table accesses, as if the name were a Lua expression.

If the variable does not exist, or is not a function, false will be returned and a warning issued.

For more information about calling Lua functions and the return values, see LuaSandboxFunction::call.

# Parameters

`name`  
Lua variable name.

`args`  
Arguments to the function.

# Return Values

Returns an `array` of values returned by the Lua function, which may be empty, .

# Examples

<div class="example">

<div class="title">

Calling a Lua function

</div>

```
<?php

// create a new LuaSandbox
$sandbox = new LuaSandbox();

// Call Lua's string.match
$captures = $sandbox->callFunction( 'string.match', $string, $pattern );

?>

   
```

</div>
