<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getenv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getEnv

Retrieve an ENV variable

# Description

    mixed Yaf_Request_Abstract::getEnv(string $name, [mixed $default])

Retrieves a ENV variable.

# Parameters

`name`  
The variable name.

`default`  
The value to return if the variable is not found.

# Return Values

The variable value, or `default` if it is not found.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getEnv example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the process runs with APPLICATION_ENV=development
        $env = $this->getRequest()->getEnv("APPLICATION_ENV", "production");

        var_dump($env);
    }
}
?>
   
```

    string(11) "development"

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
