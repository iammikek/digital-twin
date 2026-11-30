<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/luasandbox/loadstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaSandbox::loadString

Load Lua code into the Lua environment

# Description

    LuaSandboxFunction LuaSandbox::loadString(string $code, [string $chunkName = ''])

Loads Lua code into the Lua environment.

This is the equivalent of standard Lua's `loadstring()` function.

# Parameters

`code`  
Lua code.

`chunkName`  
Name for the loaded chunk, for use in error traces.

# Return Values

Returns a `LuaSandboxFunction` which, when executed, will execute the passed `$code`.

# Examples

<div class="example">

<div class="title">

Loading code into Lua

</div>

```
<?php

// create a new LuaSandbox
$sandbox = new LuaSandbox();

// Load the code
$function = $sandbox->loadString(
<<<CODE
    return "Hello, world"
CODE
);

// Execute the loaded code
var_dump( $function->call() );

?>

   
```

    array(1) {
      [0]=>
      string(12) "Hello, world"
    }

       

</div>

# See Also

LuaSandbox::registerLibrary

LuaSandbox::wrapPhpFunction
