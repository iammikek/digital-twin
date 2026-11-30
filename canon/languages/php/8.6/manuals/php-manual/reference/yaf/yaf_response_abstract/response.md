<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/response.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::response

Send the response

# Description

    bool Yaf_Response_Abstract::response()

Send the response: the headers and all body blocks, in order.

# Parameters

# Return Values

Returns `true` on success, or `null` on failure.

# Examples

<div class="example">

<div class="title">

`Yaf_Response_Abstract::response` example

</div>

```
<?php
$response = new Yaf_Response_Http();

$response->setBody("Hello")->setBody(" World", "footer");

$response->response();
?>
   
```

    Hello World
       

</div>

# See Also

Yaf_Response_Abstract::setBody

Yaf_Response_Abstract::clearBody
