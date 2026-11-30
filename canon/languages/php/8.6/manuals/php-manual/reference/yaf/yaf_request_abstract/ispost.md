<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/ispost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isPost

Determine if the request is a POST request

# Description

    bool Yaf_Request_Abstract::isPost()

Checks whether the request was sent with the POST method.

# Parameters

# Return Values

Returns `true` if the request method is POST, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isPost example

</div>

```
<?php
class LoginController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the form was submitted with POST /login
        var_dump($this->getRequest()->isPost());
    }
}
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
