<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getRequest

Retrieve the request instance

# Description

    Yaf_Request_Abstract Yaf_Dispatcher::getRequest()

Retrieve the request object held by the dispatcher.

# Parameters

# Return Values

The `Yaf_Request_Abstract` instance, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getRequest example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = Yaf_Dispatcher::getInstance()->getRequest();

        // The dispatcher holds the very same request object that is
        // passed to the controller
        var_dump($request === $this->getRequest());

        return false;
    }
}
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Dispatcher::setRequest, `Yaf_Request_Abstract`
