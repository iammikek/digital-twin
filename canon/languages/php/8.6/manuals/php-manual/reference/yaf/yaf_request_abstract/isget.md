<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isGet

Determine if the request is a GET request

# Description

    bool Yaf_Request_Abstract::isGet()

Checks whether the request was sent with the GET method.

# Parameters

# Return Values

Returns `true` if the request method is GET, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isGet example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = $this->getRequest();

        // Assuming the request was sent with GET /index
        var_dump($request->isGet(), $request->isPost());
    }
}
?>
   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
