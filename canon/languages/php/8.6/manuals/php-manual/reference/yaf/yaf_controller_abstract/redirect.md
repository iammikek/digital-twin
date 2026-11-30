<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/redirect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::redirect

Redirect to a URL

# Description

    bool Yaf_Controller_Abstract::redirect(string $url)

Redirects the client to another URL by sending a `Location` header (HTTP status 302).

# Parameters

`url`  
The URL to redirect to.

# Return Values

Returns `true` on success, or `false` / `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::redirect example

</div>

```
<?php
class AccountController extends Yaf_Controller_Abstract
{
    public function loginAction() {
        if (!$this->getRequest()->getParam("user")) {
            // send a Location header with HTTP status 302
            $this->redirect("http://www.example.com/account/login/");
            return false; // skip auto-rendering
        }
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::forward, Yaf_Response_Abstract::setRedirect
