<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/del.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::del

Remove a session key

# Description

    bool Yaf_Session::del(string $name)

Removes a session key and its value.

# Parameters

`name`  
The session key to remove.

# Return Values

Returns `true` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Session::del example

</div>

```
<?php
class VerifyController extends Yaf_Controller_Abstract
{
    public function captchaAction()
    {
        $session = Yaf_Session::getInstance();
        $session->start();

        $expected = $session->get("captcha_code");

        // one-time code: remove it right after use
        $session->del("captcha_code");

        if ($expected === null
            || $this->getRequest()->getPost("code") !== $expected) {
            echo "invalid captcha";
        }
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::get

Yaf_Session::set

Yaf_Session::has
