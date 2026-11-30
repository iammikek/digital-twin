<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/getcookie.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::getCookie

Fetch a COOKIE variable

# Description

    mixed Yaf_Request_Abstract::getCookie([string $name], [mixed $default])

Retrieves a variable from \$\_COOKIE.

# Parameters

`name`  
The variable name. If omitted, the whole array is returned.

`default`  
The value to return if the variable is not found.

# Return Values

The cookie value, or `default` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::getCookie example

</div>

```
<?php
class UserController extends Yaf_Controller_Abstract
{
    public function profileAction()
    {
        $request = $this->getRequest();

        $theme     = $request->getCookie("theme", "light");
        $sessionId = $request->getCookie("sid");

        var_dump($theme, $sessionId);
    }
}
?>
   
```

    string(4) "dark"
    string(8) "1f2a3b4c"

       

</div>

# See Also

Yaf_Request_Abstract::getQuery

Yaf_Request_Abstract::getRequest

Yaf_Request_Abstract::getPost

Yaf_Request_Abstract::getCookie

Yaf_Request_Abstract::getFiles

Yaf_Request_Abstract::getParam
