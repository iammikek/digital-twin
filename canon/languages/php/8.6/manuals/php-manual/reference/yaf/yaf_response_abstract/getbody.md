<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/getbody.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::getBody

Retrieve a response body block

# Description

    mixed Yaf_Response_Abstract::getBody([string $key])

Retrieve the content of a response body block.

# Parameters

`key`  
The content key. If not specified, the DEFAULT_BODY block is used; pass `null` to get all content blocks as an array.

# Return Values

The content string, or an array of all content blocks when `key` is `null`. Returns an empty string if the block is not set.

# Examples

<div class="example">

<div class="title">

`Yaf_Response_Abstract::getBody` example

</div>

```
<?php
$response = new Yaf_Response_Http();

$response->setBody("Hello")->setBody(" World", "footer");

var_dump($response->getBody());
var_dump($response->getBody(Yaf_Response_Abstract::DEFAULT_BODY));
var_dump($response->getBody("footer"));
var_dump($response->getBody(NULL));
?>
   
```

    string(5) "Hello"
    string(5) "Hello"
    string(6) " World"
    array(2) {
      ["content"]=>
      string(5) "Hello"
      ["footer"]=>
      string(6) " World"
    }
       

</div>

# See Also

Yaf_Response_Abstract::setBody

Yaf_Response_Abstract::appendBody

Yaf_Response_Abstract::prependBody

Yaf_Response_Abstract::clearBody
