<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_response_abstract/setredirect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Response_Abstract::setRedirect

Redirect to another URL

# Description

    bool Yaf_Response_Abstract::setRedirect(string $url)

Redirect the client to another URL (sends a Location header).

# Parameters

`url`  
The URL to redirect to.

# Return Values

Returns `true` on success, or `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Response_Abstract::setRedirect example

</div>

```
<?php
class AccountController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        if (!Yaf_Session::getInstance()->has("login")) {
            /* send a Location header pointing to the login page */
            $this->getResponse()->setRedirect("/account/login");
            return false; // nothing to render here
        }
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::redirect
