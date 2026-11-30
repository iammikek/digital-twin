<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/ispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isPatch

Determine if the request is a PATCH request

# Description

    bool Yaf_Request_Abstract::isPatch()

Checks whether the request was sent with the PATCH method.

# Parameters

# Return Values

Returns `true` if the request method is PATCH, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isPatch example

</div>

```
<?php
class ProfileController extends Yaf_Controller_Abstract
{
    public function updateAction()
    {
        // Assuming the request was sent with PATCH /profile/update
        var_dump($this->getRequest()->isPatch());
    }
}
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
