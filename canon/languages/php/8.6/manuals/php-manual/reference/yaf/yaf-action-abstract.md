<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-action-abstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

An action can be defined in a separate file in Yaf (see `Yaf_Controller_Abstract`). That is, an action method can also be a `Yaf_Action_Abstract` class.

</div>

<div data-wrapper="1" role="class">

Since there should be a entry point which can be called by Yaf, you must implement the abstract method Yaf_Action_Abstract::execute in your custom action class.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Action_Abstract

</div>

<div data-wrapper="1" role="class">

Yaf_Action_Abstract

</div>

<div data-wrapper="1" role="class">

extends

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

\_controller

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_controller`  
The controller instance that owns this action, retrievable with Yaf_Action_Abstract::getController.

</div>
