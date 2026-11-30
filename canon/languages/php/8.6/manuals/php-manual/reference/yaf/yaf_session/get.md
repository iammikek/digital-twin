<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::get

Get a session value

# Description

    mixed Yaf_Session::get([string $name = NULL])

Retrieves a session value by name. If `name` is omitted or `null`, the entire session array is returned.

# Parameters

`name`  
The session key to retrieve, or `null` to get all session data.

# Return Values

The session value, or `null` if the key does not exist. When `name` is `null`, the full session array is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::get example

</div>

```
<?php
class ProfileController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $session = Yaf_Session::getInstance();
        $session->start();

        $userId = $session->get("user_id");
        if ($userId === null) {
            return $this->redirect("/account/login");
        }

        echo "welcome back, user #", $userId;
    }
}
?>

   
```

</div>

# See Also

Yaf_Session::set

Yaf_Session::has

Yaf_Session::del
