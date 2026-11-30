<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/luasandbox/setmemorylimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaSandbox::setMemoryLimit

Set the memory limit for the Lua environment

# Description

    void LuaSandbox::setMemoryLimit(int $limit)

Sets the memory limit for the Lua environment.

If this limit is exceeded, a `LuaSandboxMemoryError` exception is thrown.

# Parameters

`limit`  
Memory limit in bytes.

# Return Values

# Examples

<div class="example">

<div class="title">

Calling a Lua function

</div>

```
<?php

// create a new LuaSandbox
$sandbox = new LuaSandbox();

// set a memory limit
$sandbox->setMemoryLimit( 50 * 1024 * 1024 );

// Run Lua code
$sandbox->loadString( 'local x = "x"; while true do x = x .. x; end' )->call();

?>

   
```

    PHP Fatal error:  Uncaught LuaSandboxMemoryError: not enough memory

       

</div>

# See Also

LuaSandbox::getMemoryUsage

LuaSandbox::getPeakMemoryUsage

LuaSandbox::setCPULimit
