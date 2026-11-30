<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::set

Set a session value

# Description

    bool Yaf_Session::set(string $name, mixed $value)

Sets a session value.

# Parameters

`name`  
The session key to set.

`value`  
The value to store.

# Return Values

Returns `true` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Session::set example

</div>

```
<?php
class LoginController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        // ... verify the credentials against the database
        $session = Yaf_Session::getInstance();
        $session->start();

        $session->set("user_id", $user->getId());
        $session->set("login_time", time());

        return $this->redirect("/dashboard");
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::get

Yaf_Session::has

Yaf_Session::del
