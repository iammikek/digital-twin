<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getRequest

Fetch a REQUEST variable

# Description

    mixed Yaf_Request_Abstract::getRequest([string $name], [mixed $default])

Retrieves a variable from \$\_REQUEST.

# Parameters

`name`  
The variable name. If omitted, the whole array is returned.

`default`  
The value to return if the variable is not found.

# Return Values

The \$\_REQUEST variable value, or `default` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getRequest example

</div>

```
<?php
class SearchController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the request is /search?keyword=yaf
        $keyword = $this->getRequest()->getRequest("keyword");
        $source  = $this->getRequest()->getRequest("source", "web");

        var_dump($keyword, $source);
    }
}
?>
   
```

    string(3) "yaf"
    string(3) "web"

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
