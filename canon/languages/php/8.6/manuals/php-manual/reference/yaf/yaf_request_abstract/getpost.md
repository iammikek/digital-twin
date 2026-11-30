<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getpost.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getPost

Fetch a POST parameter

# Description

    mixed Yaf_Request_Abstract::getPost([string $name], [mixed $default])

Retrieves a variable from \$\_POST.

# Parameters

`name`  
The variable name. If omitted, the whole array is returned.

`default`  
The value to return if the variable is not found.

# Return Values

The POST parameter value, or `default` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getPost example

</div>

```
<?php
class LoginController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // Assuming the form was submitted with POST /login
        if ($this->getRequest()->isPost()) {
            $username = $this->getRequest()->getPost("username");
            $remember = $this->getRequest()->getPost("remember", "no");

            var_dump($username, $remember);
        }
    }
}
?>
   
```

    string(8) "laruence"
    string(3) "yes"

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
