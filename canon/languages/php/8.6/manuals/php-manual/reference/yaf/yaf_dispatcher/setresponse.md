<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/setresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::setResponse

Set the response object

# Description

    Yaf_Dispatcher Yaf_Dispatcher::setResponse(Yaf_Response_Abstract $response)

Set the response object used by the dispatcher. This allows using a custom response implementation instead of the built-in ones.

# Parameters

`response`  
A `Yaf_Response_Abstract` instance.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::setResponse example

</div>

```
<?php
class ApiResponse extends Yaf_Response_Http
{
    public function response()
    {
        header("Content-Type: application/json");
        parent::response();
    }
}

$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

Yaf_Dispatcher::getInstance()->setResponse(new ApiResponse());

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::getResponse, Yaf_Dispatcher::setRequest
