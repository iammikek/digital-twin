<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_router/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Router::\_\_construct

Yaf_Router constructor

# Description

public

Yaf_Router::\_\_construct

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Yaf_Router::\_\_construct example

</div>

In normal usage the router is not constructed manually, it is owned by the dispatcher:

```
<?php
/* in index.php or a plugin, obtain the router from the dispatcher */
$router = Yaf_Dispatcher::getInstance()->getRouter();
var_dump($router);
?>

   
```

    object(Yaf_Router)#4 (1) {
    }

       

</div>

# See Also

Yaf_Dispatcher::getRouter

Yaf_Router::addRoute
