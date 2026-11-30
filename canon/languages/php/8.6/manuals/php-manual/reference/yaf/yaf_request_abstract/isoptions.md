<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isoptions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isOptions

Determine if the request is a OPTIONS request

# Description

    bool Yaf_Request_Abstract::isOptions()

Checks whether the request was sent with the OPTIONS method.

# Parameters

# Return Values

Returns `true` if the request method is OPTIONS, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isOptions example

</div>

```
<?php
class ApiController extends Yaf_Controller_Abstract
{
    public function corsAction()
    {
        // Assuming the browser sends a CORS preflight request
        if ($this->getRequest()->isOptions()) {
            $this->getResponse()
                 ->setHeader("Allow", "GET, POST, OPTIONS")
                 ->setBody("");
            return false;
        }
    }
}
?>
   
```

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
