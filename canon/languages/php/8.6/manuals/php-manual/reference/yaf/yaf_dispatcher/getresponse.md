<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getResponse

Get the response object

# Description

    Yaf_Response_Abstract Yaf_Dispatcher::getResponse()

Retrieve the `Yaf_Response_Abstract` instance used by the dispatcher.

# Parameters

# Return Values

The `Yaf_Response_Abstract` instance, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getResponse example

</div>

```
<?php
class CharsetPlugin extends Yaf_Plugin_Abstract
{
    public function preDispatch(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)
    {
        // Same response object as the one held by the dispatcher
        Yaf_Dispatcher::getInstance()->getResponse()->setHeader(
            "Content-Type", "text/html; charset=utf-8"
        );
    }
}
?>

   
```

</div>

# See Also

Yaf_Dispatcher::setResponse, `Yaf_Response_Abstract`
