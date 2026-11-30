<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/setparam.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::setParam

Set a parameter to the request

# Description

    Yaf_Request_Abstract Yaf_Request_Abstract::setParam(mixed $name, [mixed $value])

Set a parameter to the request, which can be retrieved by Yaf_Request_Abstract::getParam.

If called with a single array argument, every key/value pair is set as a parameter.

# Parameters

`name`  
The parameter name, or an array of key/value pairs.

`value`  
The parameter value. Required unless `name` is an array.

# Return Values

Returns the request object itself on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::setParam example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $request = $this->getRequest();

        $request->setParam("referrer", "newsletter");
        $request->setParam(["source" => "email", "campaign" => "spring"]);

        var_dump($request->getParam("referrer"));
        var_dump($request->getParams());
    }
}
?>
   
```

    string(10) "newsletter"
    array(3) {
      ["referrer"]=>
      string(10) "newsletter"
      ["source"]=>
      string(5) "email"
      ["campaign"]=>
      string(6) "spring"
    }

       

</div>

# See Also

Yaf_Request_Abstract::getParam

Yaf_Request_Abstract::getParams

Yaf_Request_Abstract::clearParams
