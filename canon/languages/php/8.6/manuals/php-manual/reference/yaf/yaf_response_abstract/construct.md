<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::\_\_construct

Construct a response

# Description

public

Yaf_Response_Abstract::\_\_construct

Construct a response object. The constructor takes no arguments; the concrete subclasses like `Yaf_Response_Http` and `Yaf_Response_Cli` initialize their own defaults (an HTTP response starts with the `200` response code, for example).

> [!NOTE]
> Usually a response object does not need to be constructed manually: Yaf_Dispatcher::getResponse returns the one created by the dispatcher.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::\_\_construct example

</div>

```
<?php
/* usually there is no need to construct a response manually:
 * the dispatcher creates one and hands it out */
$response = Yaf_Dispatcher::getInstance()->getResponse();

/* constructing directly is mostly useful in tests */
$response = new Yaf_Response_Http();
$response->setBody("Hello World");

echo $response;
?>

   
```

    Hello World
       

</div>

# See Also

Yaf_Dispatcher::getResponse

Yaf_Response_Abstract::response
