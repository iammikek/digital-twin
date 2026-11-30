<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/appendbody.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::appendBody

Append to the response body

# Description

    Yaf_Response_Abstract Yaf_Response_Abstract::appendBody(string $body, [string $key])

Append to the response body

# Parameters

`body`  
The content string.

`key`  
the content key. If not specified, `Yaf_Response_Abstract::DEFAULT_BODY` will be used.

# Return Values

Returns the response object itself on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

`Yaf_Response_Abstract::appendBody` example

</div>

```
<?php
$response = new Yaf_Response_Http();

$response->setBody("Hello")->appendBody(" World");

echo $response;
?>
   
```

    Hello World
       

</div>

# See Also

Yaf_Response_Abstract::getBody

Yaf_Response_Abstract::setBody

Yaf_Response_Abstract::prependBody

Yaf_Response_Abstract::clearBody
