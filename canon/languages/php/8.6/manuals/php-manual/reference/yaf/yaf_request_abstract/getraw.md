<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getraw.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getRaw

Retrieve the raw request body

# Description

    string Yaf_Request_Abstract::getRaw()

Retrieves the raw request body.

# Parameters

# Return Values

The raw request body as a string, or `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getRaw example

</div>

```
<?php
class ApiController extends Yaf_Controller_Abstract
{
    public function createAction()
    {
        // Assuming the client POSTs '{"name":"yaf","version":3}'
        $raw  = $this->getRequest()->getRaw();
        $data = json_decode($raw, true);

        var_dump($data);
    }
}
?>
   
```

    array(2) {
      ["name"]=>
      string(3) "yaf"
      ["version"]=>
      int(3)
    }

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
