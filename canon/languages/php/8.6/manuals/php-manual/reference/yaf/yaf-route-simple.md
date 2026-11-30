<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-route-simple.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Route_Simple` resolves the route info from the query string. All you need to do is tell `Yaf_Route_Simple` which key in `$_GET` is the module, which key is the controller, and which key is the action.

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Simple::route claims the request (returns `true`) as soon as at least one of those keys is present in the query string, so routes registered after it in the stack will not be tried for such a request. It only passes (returns `false`) when none of the configured keys appear.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Route_Simple

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Simple

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Interface

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

controller

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

module

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

action

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`controller`  

`module`  

`action`  

</div>
