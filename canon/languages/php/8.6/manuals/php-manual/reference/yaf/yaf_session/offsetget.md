<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::offsetGet

Get a session value (ArrayAccess)

# Description

    mixed Yaf_Session::offsetGet(mixed $name)

Retrieves a session value by key. This method is an alias of Yaf_Session::get and is called when array syntax is used to read a session object.

# Parameters

`name`  
The session key to retrieve.

# Return Values

The session value, or `null` if the key does not exist.

# Examples

<div class="example">

<div class="title">

Yaf_Session::offsetGet example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $session = Yaf_Session::getInstance();
        $session->start();

        // reading with array syntax calls offsetGet()
        $userId = $session["user_id"];
        if ($userId === null) {
            return $this->redirect("/account/login");
        }

        echo "logged in as user #", $userId;
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::get

Yaf_Session::offsetSet

Yaf_Session::offsetUnset
