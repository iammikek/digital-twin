<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::\_\_toString

Retrieve all bodys as string

# Description

    string Yaf_Response_Abstract::__toString()

Returns all body blocks of the response, concatenated into a single string in the order in which they were added. This is what is output when a response object is used in a string context.

# Parameters

# Return Values

The response body as a string.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::\_\_toString example

</div>

```
<?php
$response = new Yaf_Response_Http();

$response->setBody("Hello")->setBody(" World", "footer");

/* using the response in a string context renders all body blocks */
echo $response;
var_dump((string) $response);
?>

   
```

    Hello World
    string(11) "Hello World"
       

</div>

# See Also

Yaf_Response_Abstract::getBody

Yaf_Response_Abstract::setBody

Yaf_Response_Abstract::response
