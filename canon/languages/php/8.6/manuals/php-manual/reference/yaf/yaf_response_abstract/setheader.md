<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/setheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::setHeader

Set an HTTP response header

# Description

    bool Yaf_Response_Abstract::setHeader(string $name, string $value, [bool $replace = false], [int $response_code = 0])

Set an HTTP response header.

> [!NOTE]
> This method is only fully implemented in the `Yaf_Response_Http` subclass. In the abstract class it is a stub.

# Parameters

`name`  
The header name.

`value`  
The header value.

`replace`  
Whether to replace any existing header with the same name. If `false`, the new value is appended to the existing one, separated by a comma. Note that, although the declared default is `false`, the current implementation replaces the existing header when this parameter is omitted.

`response_code`  
If non-zero, the HTTP response code to set on the response.

# Return Values

Returns `true` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::setHeader example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $response = $this->getResponse();

        $response->setHeader("Content-Type", "application/json");

        /* send a 401 and ask for credentials */
        $response->setHeader("WWW-Authenticate", 'Basic realm="Member Area"', true, 401);
    }
}
?>

   
```

</div>

# See Also

Yaf_Response_Abstract::getHeader

Yaf_Response_Abstract::clearHeaders

Yaf_Response_Abstract::setAllHeaders
