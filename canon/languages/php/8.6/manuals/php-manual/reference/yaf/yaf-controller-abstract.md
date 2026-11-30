<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-controller-abstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Controller_Abstract` is the heart of Yaf's system. MVC stands for Model-View-Controller and is a design pattern targeted at separating application logic from display logic.

</div>

<div data-wrapper="1" role="class">

Every custom controller shall inherit `Yaf_Controller_Abstract`.

</div>

<div data-wrapper="1" role="class">

Since Yaf_Controller_Abstract::\_\_construct is called by Yaf with no arguments, `Yaf_Controller_Abstract` provides an alternative constructor-like hook: Yaf_Controller_Abstract::init.

</div>

<div data-wrapper="1" role="class">

If you have defined a init() method in your custom controller, it will be called as long as the controller was instantiated.

</div>

<div data-wrapper="1" role="class">

Action may have arguments, when a request coming, if there are the same name variable in the request parameters(see Yaf_Request_Abstract::getParam) after routed, Yaf will pass them to the action method (see Yaf_Action_Abstract::execute).

</div>

> [!NOTE]
> These arguments are directly fetched without filtering, it should be carefully processed before use them.

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Controller_Abstract

</div>

<div data-wrapper="1" role="class">

abstract

</div>

<div data-wrapper="1" role="class">

Yaf_Controller_Abstract

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

actions

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_module

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_name

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_request

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_response

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_invoke_args

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_view

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`actions`  
You can also define an action method in a separate PHP script by using this property and `Yaf_Action_Abstract`.

<div class="example">

<div class="title">

define action in a separate file

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract {
    protected $actions = array(
        /** now dummyAction is defined in a separate file */
        "dummy" => "actions/Dummy_action.php",
    );

    /* action method may have arguments */
    public function indexAction($name, $id) {
       /* $name and $id are unsafe raw data */
       assert($name == $this->getRequest()->getParam("name"));
       assert($id   == $this->_request->getParam("id"));
    }
}
?>

        
```

</div>

<div class="example">

<div class="title">

Dummy_action.php

</div>

```
<?php
class DummyAction extends Yaf_Action_Abstract {
    /* an action class shall define this method as the entry point */
    public function execute() {
    }
}
?>

        
```

</div>

`_module`  
The name of the module the controller belongs to.

`_name`  
The name of the controller.

`_request`  
The current `Yaf_Request_Abstract` object.

`_response`  
The current `Yaf_Response_Abstract` object.

`_invoke_args`  
The invocation arguments passed to the action through Yaf_Controller_Abstract::forward, as an array keyed by argument name.

`_view`  
The `Yaf_View_Interface` object used to render views.

</div>
