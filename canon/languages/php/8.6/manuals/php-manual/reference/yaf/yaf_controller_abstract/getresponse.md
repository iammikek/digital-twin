<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getResponse

Retrieve current response object

# Description

    Yaf_Response_Abstract Yaf_Controller_Abstract::getResponse()

Returns the `Yaf_Response_Abstract` instance associated with this controller.

# Parameters

# Return Values

A `Yaf_Response_Abstract` instance, or `null` if no response is available.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getResponse example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function apiAction() {
        // build the answer ourselves, no template needed
        Yaf_Dispatcher::getInstance()->disableView();

        $response = $this->getResponse();
        $response->setHeader("Content-Type", "application/json");
        $response->setBody(json_encode(array("name" => "yaf")));
        // Yaf sends the body after the dispatch loop finishes
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::getRequest, `Yaf_Response_Abstract`
