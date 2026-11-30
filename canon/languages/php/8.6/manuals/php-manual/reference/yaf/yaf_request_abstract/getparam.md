<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getparam.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getParam

Retrieve a parameter

# Description

    mixed Yaf_Request_Abstract::getParam(string $name, [mixed $default])

Retrieves a parameter (a named routing/action parameter) from the request.

# Parameters

`name`  
The parameter name.

`default`  
The value to return if the parameter is not set.

# Return Values

The parameter value, or `default` if it was provided, `null` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getParam example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function viewAction()
    {
        $request = $this->getRequest();

        // Assuming the request is /product/view/id/17
        $id       = (int) $request->getParam("id");
        $referrer = $request->getParam("referrer", "direct");

        var_dump($id, $referrer);
    }
}
?>
   
```

    int(17)
    string(6) "direct"

       

</div>

# See Also

Yaf_Request_Abstract::setParam

Yaf_Request_Abstract::getParams

Yaf_Request_Abstract::clearParams

Yaf_Request_Abstract::get
