<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/isdelete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isDelete

Determine if the request is a DELETE request

# Description

    bool Yaf_Request_Abstract::isDelete()

Checks whether the request was sent with the DELETE method.

# Parameters

# Return Values

Returns `true` if the request method is DELETE, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isDelete example

</div>

```
<?php
class CommentController extends Yaf_Controller_Abstract
{
    public function removeAction()
    {
        // Assuming the request was sent with DELETE /comment/remove/id/12
        var_dump($this->getRequest()->isDelete());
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

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isCli

Yaf_Request_Abstract::isXmlHttpRequest
