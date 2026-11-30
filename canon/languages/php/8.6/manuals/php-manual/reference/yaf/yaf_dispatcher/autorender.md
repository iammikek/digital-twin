<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/autorender.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::autoRender

Switch on/off autorendering

# Description

    Yaf_Dispatcher Yaf_Dispatcher::autoRender([bool $flag = null])

`Yaf_Dispatcher` will render the view automatically after dispatching an incoming request. You can prevent the rendering by calling this method with `flag` `false`.

> [!NOTE]
> You can also simply return `false` in an action to prevent the auto-rendering of that action only.

# Parameters

`flag`  
Whether to enable auto-rendering.

> [!NOTE]
> Since Yaf 2.2.0, if this parameter is not given, the current state is returned instead.

# Return Values

Returns the `Yaf_Dispatcher` object itself when `flag` is given, or a `bool` indicating whether auto-rendering is enabled when it is not.

# Examples

<div class="example">

<div class="title">

`Yaf_Dispatcher::autoRender` example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract {
     /* init method will be called as soon as a controller is initialized */
     public function init() {
         if ($this->getRequest()->isXmlHttpRequest()) {
             //do not call render for ajax request
             //we will output a json string
             Yaf_Dispatcher::getInstance()->autoRender(FALSE);
         }
     }
}
?>

   
```

</div>

# See Also

Yaf_Dispatcher::flushInstantly
