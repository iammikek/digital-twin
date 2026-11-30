<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/has.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::has

Check if a session key exists

# Description

    bool Yaf_Session::has(string $name)

Checks whether a session key exists.

# Parameters

`name`  
The session key to check.

# Return Values

Returns `true` if the key exists, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Session::has example

</div>

```
<?php
class BaseController extends Yaf_Controller_Abstract
{
    public function requireLogin()
    {
        $session = Yaf_Session::getInstance();
        $session->start();

        if (!$session->has("user_id")) {
            $this->redirect("/account/login");
            return false;
        }

        return true;
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::get

Yaf_Session::set

Yaf_Session::del
