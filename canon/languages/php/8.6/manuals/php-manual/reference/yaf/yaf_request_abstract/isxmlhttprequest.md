<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isxmlhttprequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isXmlHttpRequest

Determine if the request is an Ajax request

# Description

    bool Yaf_Request_Abstract::isXmlHttpRequest()

Checks whether the request is an Ajax request by inspecting the HTTP_X_REQUESTED_WITH request header.

> [!NOTE]
> `Yaf_Request_Simple` overrides this method and always returns `false`, since command-line requests are never Ajax requests.

# Parameters

# Return Values

Returns `true` if the request is an Ajax request (the `X-Requested-With` header equals `XMLHttpRequest`), `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isXmlHttpRequest example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function viewAction()
    {
        // Assuming the request carries "X-Requested-With: XMLHttpRequest"
        if ($this->getRequest()->isXmlHttpRequest()) {
            $this->getResponse()
                 ->setHeader("Content-Type", "application/json")
                 ->setBody(json_encode(["id" => 17, "name" => "Yaf in Action"]));
            return false;
        }
    }
}
?>
   
```

    {"id":17,"name":"Yaf in Action"}

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli
