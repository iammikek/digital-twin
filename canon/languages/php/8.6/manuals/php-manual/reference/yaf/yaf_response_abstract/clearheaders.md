<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/clearheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::clearHeaders

Remove all response headers

# Description

    Yaf_Response_Abstract Yaf_Response_Abstract::clearHeaders()

Remove all HTTP response headers that have been set.

> [!NOTE]
> This method is only fully implemented in the `Yaf_Response_Http` subclass. In the abstract class it is a stub.

# Parameters

# Return Values

Returns the response object itself on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::clearHeaders example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $response = $this->getResponse();

        $response->setHeader("Content-Type", "application/json");
        $response->clearHeaders();

        var_dump($response->getHeader()); // array(0) { }
    }
}
?>

   
```

</div>

# See Also

Yaf_Response_Abstract::setHeader

Yaf_Response_Abstract::getHeader

Yaf_Response_Abstract::setAllHeaders
