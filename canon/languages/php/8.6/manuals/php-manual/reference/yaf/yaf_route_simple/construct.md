<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_simple/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Simple::\_\_construct

Construct a simple route

# Description

public

Yaf_Route_Simple::\_\_construct

string

module_name

string

controller_name

string

action_name

Construct a simple route. A simple route reads the module, controller and action names from the query variables named as the three arguments. For example, with the constructor arguments `module`, `controller` and `action`, the route matches a request like `/?module=foo&controller=bar&action=list`.

# Parameters

`module_name`  
The name of the query variable that carries the module name.

`controller_name`  
The name of the query variable that carries the controller name.

`action_name`  
The name of the query variable that carries the action name.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Route_Simple::\_\_construct example

</div>

```
<?php
/**
 * Add a simple route to the Yaf_Router route stack.
 *
 * The route matches requests like:
 * http://yourdomain.com/index.php?m=main&c=product&a=detail
 */
Yaf_Dispatcher::getInstance()->getRouter()->addRoute("simple",
    new Yaf_Route_Simple("m", "c", "a")
);
?>

   
```

    /* http://yourdomain.com/index.php?m=main&c=product&a=detail
     * routes to the following values:
     */
    array(
      "module"     => "main",
      "controller" => "product",
      "action"     => "detail",
    )

       

</div>

# See Also

Yaf_Route_Simple::route

Yaf_Route_Simple::assemble
