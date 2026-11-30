<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-route-interface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Route_Interface` defines the contract every route must implement: Yaf_Route_Interface::route, which inspects the request and claims it by setting the module, controller and action (and optionally request parameters), and Yaf_Route_Interface::assemble, which builds a URL from route info.

</div>

<div data-wrapper="1" role="class">

Implement this interface to define a custom route, and register it on the router with Yaf_Router::addRoute. The built-in route classes (`Yaf_Route_Static`, `Yaf_Route_Simple`, `Yaf_Route_Supervar`, `Yaf_Route_Rewrite`, `Yaf_Route_Regex` and `Yaf_Route_Map`) all implement it.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Route_Interface

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Interface

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
