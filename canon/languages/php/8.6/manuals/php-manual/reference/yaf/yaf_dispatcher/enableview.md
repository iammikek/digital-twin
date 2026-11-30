<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/enableview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::enableView

Enable view rendering

# Description

    Yaf_Dispatcher Yaf_Dispatcher::enableView()

Turn on view rendering. This is the opposite of Yaf_Dispatcher::disableView.

# Parameters

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::enableView example

</div>

```
<?php
class ApiPlugin extends Yaf_Plugin_Abstract
{
    public function routerStartup(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)
    {
        $dispatcher = Yaf_Dispatcher::getInstance();

        if ($request->getModuleName() === "Api") {
            // API actions emit JSON themselves, no view rendering wanted
            $dispatcher->disableView();
        } else {
            $dispatcher->enableView();
        }
    }
}
?>

   
```

</div>

# See Also

Yaf_Dispatcher::disableView, Yaf_Dispatcher::autoRender
