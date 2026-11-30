<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getinvokeargs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getInvokeArgs

Retrieve all action invocation arguments

# Description

    array Yaf_Controller_Abstract::getInvokeArgs()

Returns all invocation arguments of the current action, as an array keyed by argument name. Invocation arguments are passed to the action through Yaf_Controller_Abstract::forward.

# Parameters

# Return Values

An array of invocation arguments, or `null` if none were given.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getInvokeArgs example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        $this->forward("list", array("category" => "book", "page" => 2));
        return false; // ends the current flow
    }

    public function listAction() {
        // all invocation arguments of the current action
        var_dump($this->getInvokeArgs());
    }
}
?>

   
```

    array(2) {
      ["category"]=>
      string(4) "book"
      ["page"]=>
      int(2)
    }

       

</div>

# See Also

Yaf_Controller_Abstract::getInvokeArg, Yaf_Controller_Abstract::forward
