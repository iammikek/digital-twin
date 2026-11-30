<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::get

Retrieve a variable from the request

# Description

    mixed Yaf_Request_Abstract::get(string $name, [mixed $default])

Retrieves a variable from the request. The search order is: request parameters set by Yaf_Request_Abstract::setParam, then POST, GET, COOKIE, SERVER.

# Parameters

`name`  
The variable name.

`default`  
The value to return if the variable is not found.

# Return Values

The value if found, or `default` if it was provided, `null` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::get example

</div>

```
<?php
class SearchController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = $this->getRequest();

        // Assuming the request is /search?keyword=yaf&page=2
        $keyword = $request->get("keyword");
        $page    = (int) $request->get("page", 1);
        $sort    = $request->get("sort", "relevance");

        var_dump($keyword, $page, $sort);
    }
}
?>
   
```

    string(3) "yaf"
    int(2)
    string(9) "relevance"

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
