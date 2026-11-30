<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_map/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Map::\_\_construct

Construct a map route

# Description

public

Yaf_Route_Map::\_\_construct

bool

controller_prefer

false

string

delimiter

''

Construct a map route. A map route maps the whole URI to a controller name or an action name.

# Parameters

`controller_prefer`  
Whether to map the URI to a controller name. If `false`, the URI is mapped to an action name.

`delimiter`  
The delimiter used to separate the mapped name from the request parameters in the URI. If it occurs as a path segment preceded by a slash, everything after it is parsed as request parameters instead of being part of the mapped name. If empty, no such splitting happens during routing.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Map` example

</div>

```
<?php
/**
 * Add a map route to the Yaf_Router route stack
 */
Yaf_Dispatcher::getInstance()->getRouter()->addRoute("name",
    new Yaf_Route_Map());
?>

   
```

    /* for http://yourdomain.com/product/foo/bar
     * the request will carry the following values:
     */
    array(
      "action" => "product_foo_bar",
    )

       

</div>

<div class="example">

<div class="title">

`Yaf_Route_Map` example

</div>

```
<?php
/**
 * Add a map route with a delimiter to the Yaf_Router route stack
 */
Yaf_Dispatcher::getInstance()->getRouter()->addRoute("name",
    new Yaf_Route_Map(true, "_"));
?>

   
```

    /* for http://yourdomain.com/user/list/_/foo/22
     * the request will carry the following values:
     */
    array(
        "controller" => "User_List",
    )

    /**
     * and request parameters:
     */
    array(
      "foo" => "22",
    )

       

</div>

<div class="example">

<div class="title">

`Yaf_Route_Map` example

</div>

```
<?php
/**
 * Add a map route to the route stack by calling addConfig
 */
$config = array(
    "name" => array(
       "type"             => "map", // Yaf_Route_Map route
       "controllerPrefer" => FALSE,
       "delimiter"        => "#!",
    ),
);
Yaf_Dispatcher::getInstance()->getRouter()->addConfig(
    new Yaf_Config_Simple($config));
?>

   
```

</div>

# See Also

Yaf_Route_Map::route

Yaf_Route_Map::assemble
