<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/getheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::getHeader

Retrieve an HTTP response header

# Description

    string Yaf_Response_Abstract::getHeader([string $name])

Retrieve an HTTP response header.

> [!NOTE]
> This method is only fully implemented in the `Yaf_Response_Http` subclass. In the abstract class it is a stub.

# Parameters

`name`  
The header name. If omitted, all headers are returned as an array.

# Return Values

The header value as a string, or an array of all headers when the name is omitted. Returns `null` if the requested header is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::getHeader example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $response = $this->getResponse();
        $response->setHeader("Content-Type", "application/json");

        var_dump($response->getHeader("Content-Type"));
        var_dump($response->getHeader()); // all headers
        var_dump($response->getHeader("X-Missing"));
    }
}
?>

   
```

    string(16) "application/json"
    array(1) {
      ["Content-Type"]=>
      string(16) "application/json"
    }
    NULL
       

</div>

# See Also

Yaf_Response_Abstract::setHeader

Yaf_Response_Abstract::clearHeaders

Yaf_Response_Abstract::setAllHeaders
