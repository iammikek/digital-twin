<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/offsetset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::offsetSet

Set a session value (ArrayAccess)

# Description

    void Yaf_Session::offsetSet(mixed $name, mixed $value)

Sets a session value. This method is called when array syntax is used to write to a session object.

# Parameters

`name`  
The session key to set.

`value`  
The value to store.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::offsetSet example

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

        // writing with array syntax calls offsetSet()
        $session["user_id"] = $user->getId();
        $session["login_time"] = time();

        return $this->redirect("/dashboard");
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::set

Yaf_Session::offsetGet

Yaf_Session::offsetUnset
