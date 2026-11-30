<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getquery.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getQuery

Fetch a query parameter

# Description

    mixed Yaf_Request_Abstract::getQuery([string $name], [mixed $default])

Retrieves a variable from \$\_GET.

# Parameters

`name`  
The variable name. If omitted, the whole array is returned.

`default`  
The value to return if the variable is not found.

# Return Values

The query parameter value, or `default` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getQuery example

</div>

```
<?php
class SearchController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the request is /search?keyword=yaf&page=2
        $keyword = $this->getRequest()->getQuery("keyword");
        $page    = (int) $this->getRequest()->getQuery("page", 1);

        var_dump($keyword, $page);
    }
}
?>
   
```

    string(3) "yaf"
    int(2)

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
