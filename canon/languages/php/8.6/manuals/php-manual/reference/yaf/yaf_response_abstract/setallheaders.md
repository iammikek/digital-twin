<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/setallheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::setAllHeaders

Set all HTTP response headers

# Description

    bool Yaf_Response_Abstract::setAllHeaders(array $headers)

Set all HTTP response headers at once.

> [!NOTE]
> This method is only fully implemented in the `Yaf_Response_Http` subclass. In the abstract class it is a stub.

# Parameters

`headers`  
An array of header name/value pairs. Any existing header with the same name is replaced.

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::setAllHeaders example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $this->getResponse()->setAllHeaders(array(
            "Content-Type"  => "application/json; charset=utf-8",
            "Cache-Control" => "no-cache",
            "X-Request-Id"  => "7f3c2d91",
        ));
    }
}
?>

   
```

</div>

# See Also

Yaf_Response_Abstract::setHeader

Yaf_Response_Abstract::getHeader

Yaf_Response_Abstract::clearHeaders
