<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getinvokearg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getInvokeArg

Retrieve one action invocation argument

# Description

    string Yaf_Controller_Abstract::getInvokeArg(string $name)

Returns a single invocation argument of the current action, given its name. Invocation arguments are passed to the action through Yaf_Controller_Abstract::forward.

# Parameters

`name`  
The name of the invocation argument to retrieve.

# Return Values

The argument value, or `null` if it does not exist.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getInvokeArg example

</div>

```
<?php
class UserController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // forward to the profile action of this controller,
        // carrying invocation arguments
        $this->forward("profile", array("name" => "laruence"));
        return false; // ends the current flow
    }

    public function profileAction() {
        // retrieve one invocation argument by name
        var_dump($this->getInvokeArg("name"));
        var_dump($this->getInvokeArg("missing"));
    }
}
?>

   
```

    string(8) "laruence"
    NULL

       

</div>

# See Also

Yaf_Controller_Abstract::getInvokeArgs, Yaf_Controller_Abstract::forward
