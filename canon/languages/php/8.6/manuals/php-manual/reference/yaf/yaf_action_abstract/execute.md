<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_action_abstract/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Action_Abstract::execute

Action entry point

# Description

    mixed Yaf_Action_Abstract::execute(mixed $args)

user should always define this method for an action, this is the entry point of an action. Yaf_Action_Abstract::execute may have arguments.

> [!NOTE]
> The value retrieved from the request is not safe. you should do some filtering work before you use it.

# Parameters

`args`  

# Return Values

The return value of the action method is not used by Yaf; output is written directly or collected by the view engine.

# Examples

<div class="example">

<div class="title">

`Yaf_Action_Abstract::execute`example

</div>

```
<?php
/** 
 * A controller example
 */
class ProductController extends Yaf_Controller_Abstract {
      protected $actions = array(
          "index" => "actions/Index.php",
      );
}
?>

   
```

</div>

<div class="example">

<div class="title">

`Yaf_Action_Abstract::execute`example

</div>

```
<?php
/** 
 * ListAction
 */
class ListAction extends Yaf_Action_Abstract {
     public function execute ($name, $id) {
         assert($name == $this->getRequest()->getParam("name"));
         assert($id   == $this->getRequest()->getParam("id"));
     }
}
?>

   
```

    /**
     * Now assuming we are using the Yaf_Route_Static route 
     * for request: http://yourdomain/product/list/name/yaf/id/22
     * will result:
     */
     bool(true)
     bool(true)

       

</div>

# See Also

Yaf_Request_Abstract::getParam

Yaf_Controller_Abstract::forward
