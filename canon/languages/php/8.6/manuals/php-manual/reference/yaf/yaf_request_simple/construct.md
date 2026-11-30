<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_simple/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Simple::\_\_construct

Constructor of Yaf_Request_Simple

# Description

public

Yaf_Request_Simple::\_\_construct

string

method

string

module

string

controller

string

action

array

params

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Yaf_Request_Simple::\_\_construct example

</div>

```
<?php
/**
 * In a CLI script, build a request that skips the routing
 * process by giving the MVC names directly.
 */
$request = new Yaf_Request_Simple(
    "CLI",            // method
    "Index",          // module
    "Product",        // controller
    "detail",         // action
    array("id" => 10) // request parameters
);

var_dump($request->isRouted()); /* requests with MVC names are pre-routed */
var_dump($request->getModuleName());
var_dump($request->getControllerName());
var_dump($request->getActionName());
var_dump($request->getParam("id"));
?>

   
```

    bool(true)
    string(5) "Index"
    string(7) "Product"
    string(6) "detail"
    int(10)

       

</div>

# See Also

Yaf_Request_Http

Yaf_Request_Abstract::isRouted

Yaf_Request_Abstract::getParam
