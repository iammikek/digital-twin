<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isdispatched.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isDispatched

Determine if the request is dispatched

# Description

    bool Yaf_Request_Abstract::isDispatched()

Determine whether the request has been dispatched.

# Parameters

# Return Values

Returns `true` if the request has been dispatched, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isDispatched example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Stop the dispatch loop, no further action will be dispatched
        $this->getRequest()->setDispatched();

        var_dump($this->getRequest()->isDispatched());
    }
}
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Dispatcher::dispatch

Yaf_Request_Abstract::setDispatched
