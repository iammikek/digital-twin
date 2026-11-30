<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/setbody.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::setBody

Set content to the response

# Description

    Yaf_Response_Abstract Yaf_Response_Abstract::setBody(string $body, [string $key])

Set content to the response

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

`Yaf_Response_Abstract::setBody` example

</div>

```
<?php
$response = new Yaf_Response_Http();

$response->setBody("Hello")->setBody(" World", "footer");

print_r($response);
echo $response;
?>
   
```

    Yaf_Response_Http Object
    (
        [_header:protected] => Array
            (
            )

        [_body:protected] => Array
            (
                [content] => Hello
                [footer] =>  World
            )

        [_sendheader:protected] => 1
        [_response_code:protected] => 200
    )
    Hello World
       

</div>

# See Also

Yaf_Response_Abstract::getBody

Yaf_Response_Abstract::appendBody

Yaf_Response_Abstract::prependBody

Yaf_Response_Abstract::clearBody
