<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/ishead.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isHead

Determine if the request is a HEAD request

# Description

    bool Yaf_Request_Abstract::isHead()

Checks whether the request was sent with the HEAD method.

# Parameters

# Return Values

Returns `true` if the request method is HEAD, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isHead example

</div>

```
<?php
class FeedController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the request was sent with HEAD /feed
        if ($this->getRequest()->isHead()) {
            // Headers only, skip rendering the body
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

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
