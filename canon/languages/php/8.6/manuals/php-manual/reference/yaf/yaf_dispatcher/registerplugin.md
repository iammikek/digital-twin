<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/registerplugin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::registerPlugin

Register a plugin

# Description

    Yaf_Dispatcher Yaf_Dispatcher::registerPlugin(Yaf_Plugin_Abstract $plugin)

Register a plugin (see `Yaf_Plugin_Abstract`). Generally, plugins are registered in Bootstrap (see `Yaf_Bootstrap_Abstract`).

# Parameters

`plugin`  
A `Yaf_Plugin_Abstract` instance.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `false` / `null` on failure.

# Examples

<div class="example">

<div class="title">

`Yaf_Dispatcher::registerPlugin` example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract {
  public function _initPlugin(Yaf_Dispatcher $dispatcher) {
    /**
    * Yaf assumes plugin scripts under [application.directory] .  "/plugins" 
    * for this case, it will be:
    * [application.directory] . "/plugins/" . "User" . [application.ext]
    */ 
    $user = new UserPlugin();
    $dispatcher->registerPlugin($user);
  }
}
?>

   
```

</div>

# See Also

`Yaf_Plugin_Abstract`, `Yaf_Bootstrap_Abstract`
