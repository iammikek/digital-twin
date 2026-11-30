<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getException

Retrieve the exception

# Description

    Exception Yaf_Request_Abstract::getException()

Retrieve the exception caught during dispatching.

# Parameters

# Return Values

The Exception caught during dispatching, or `null` if none.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getException example

</div>

```
<?php
// In the bootstrap, enable exception catching so that any exception
// thrown during dispatching is forwarded to the error action
Yaf_Dispatcher::getInstance()->catchException(true);

class ErrorController extends Yaf_Controller_Abstract
{
    public function errorAction($exception)
    {
        var_dump($this->getRequest()->getException() === $exception);
    }
}
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Dispatcher::catchException
