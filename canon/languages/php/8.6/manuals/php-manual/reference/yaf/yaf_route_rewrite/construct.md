<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_rewrite/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Rewrite::\_\_construct

Yaf_Route_Rewrite constructor

# Description

public

Yaf_Route_Rewrite::\_\_construct

string

match

array

route

array

verify

# Parameters

`match`  
A pattern, will be used to match a request uri, if it doesn't match, `Yaf_Route_Rewrite` will return `false`.

You can use :name style to name segments matched, and use \* to match the rest of the URL segments.

`route`  
When the match pattern matches the request uri, `Yaf_Route_Rewrite` will use this to decide which module/controller/action is the destination.

Either of module/controller/action in this array is optional, if you don't assign a specific value, it will be routed to default.

`verify`  

# Return Values

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Rewrite` example

</div>

```
<?php
   /**
    * Add a rewrite route to Yaf_Router route stack
    */
    Yaf_Dispatcher::getInstance()->getRouter()->addRoute("name",
        new Yaf_Route_Rewrite(
           "/product/:name/:id/*", //match request uri leading "/product"
           array(
               'controller' => "product",  //route to product controller,
           ),
        )
    );
?>

   
```

    /* for http://yourdomain.com/product/foo/22/foo/bar
     * route will result in following values:
     */
    array(
      "controller" => "product",
      "module"     => "index", //(default)
      "action"     => "index", //(default)
    )

    /**
     * and request parameters:
     */
    array(
      "name" => "foo",
      "id"   => 22,
      "foo"  => bar
    )

       

</div>

<div class="example">

<div class="title">

`Yaf_Route_Rewrite` example

</div>

```
    <?php
   /**
    * Add a rewrite route to Yaf_Router route stack by calling addconfig
    */
    $config = array(
        "name" => array(
           "type"  => "rewrite",        //Yaf_Route_Rewrite route
           "match" => "/user-list/:id", //match only /user/list/?/
           "route" => array(
               'controller' => "user",  //route to user controller,
               'action'     => "list",  //route to list action
           ),
        ),
    );
    Yaf_Dispatcher::getInstance()->getRouter()->addConfig(
        new Yaf_Config_Simple($config));
?>

   
```

    /* for http://yourdomain.com/user-list/22
     * route will result in following values:
     */
    array(
      "controller" => "user",
      "action"     => "list",
      "module"     => "index", //(default)
    )

    /**
     * and request parameters:
     */
    array(
      "id"   => 22,
    )

       

</div>

<div class="example">

<div class="title">

`Yaf_Route_Rewrite` (as of 2.3.0) example

</div>

```
    <?php
   /**
    * Add a rewrite route use match result as m/c/a name
    */
    $config = array(
        "name" => array(
           "type"  => "rewrite",        
           "match" => "/user-list/:a/:id", //match only /user-list/*
           "route" => array(
               'controller' => "user",   //route to user controller,
               'action'     => ":a",     //route to :a action
           ),
        ),
    );
    Yaf_Dispatcher::getInstance()->getRouter()->addConfig(
        new Yaf_Config_Simple($config));
?>

   
```

    /* for http://yourdomain.com/user-list/list/22
     * route will result in following values:
     */
    array(
      "controller" => "user",
      "action"     => "list",
      "module"     => "index", //(default)
    )

    /**
     * and request parameters:
     */
    array(
      "id"   => 22,
    )

       

</div>

# See Also

Yaf_Router::addRoute

Yaf_Router::addConfig

Yaf_Route_Static

Yaf_Route_Supervar

Yaf_Route_Simple

Yaf_Route_Regex

Yaf_Route_Map
