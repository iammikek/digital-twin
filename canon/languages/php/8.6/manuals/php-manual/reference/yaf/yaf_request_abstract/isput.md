<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isput.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isPut

Determine if the request is a PUT request

# Description

    bool Yaf_Request_Abstract::isPut()

Checks whether the request was sent with the PUT method.

# Parameters

# Return Values

Returns `true` if the request method is PUT, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isPut example

</div>

```
<?php
class DocumentController extends Yaf_Controller_Abstract
{
    public function saveAction()
    {
        // Assuming the request was sent with PUT /document/save/id/17
        if ($this->getRequest()->isPut()) {
            $payload = $this->getRequest()->getRaw();
        }

        var_dump($this->getRequest()->isPut());
    }
}
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
