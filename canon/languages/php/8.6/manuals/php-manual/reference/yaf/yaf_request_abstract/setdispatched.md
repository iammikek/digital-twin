<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setdispatched.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setDispatched

Mark the request as dispatched

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setDispatched([bool $flag = true])

Mark the request as dispatched

This is called by the dispatcher after an action is executed; it stops the dispatch loop. It can be called manually, e.g. to skip the remaining dispatch iterations.

# Parameters

`flag`  
The state to set. Defaults to `true`.

# Return Values

Returns the request object itself.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setDispatched example

</div>

```
<?php
class AuthPlugin extends Yaf_Plugin_Abstract
{
    public function preDispatch(Yaf_Request_Abstract $request, Yaf_Response_Abstract $response)
    {
        if (empty($_SESSION["user_id"])) {
            // Skip the requested action and redirect to the login page
            $request->setDispatched();
            $response->setRedirect("/account/login");
        }
    }
}
?>
   
```

</div>

# See Also

Yaf_Request_Abstract::isDispatched

Yaf_Dispatcher::dispatch
