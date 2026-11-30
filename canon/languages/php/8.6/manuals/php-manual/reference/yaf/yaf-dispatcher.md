<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-dispatcher.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Dispatcher` purpose is to initialize the request environment, route the incoming request, and then dispatch any discovered actions; it aggregates any responses and returns them when the process is complete.

</div>

<div data-wrapper="1" role="class">

`Yaf_Dispatcher` also implements the Singleton pattern, meaning only a single instance of it may be available at any given time. This allows it to also act as a registry on which the other objects in the dispatch process may draw.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Dispatcher

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Yaf_Dispatcher

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_router

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_view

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

\_plugins

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

static

</div>

<div data-wrapper="1" role="class">

\_instance

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_auto_render

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_return_response

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_instantly_flush

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_default_module

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_default_controller

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_default_action

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_router`  
The `Yaf_Router` instance used by the dispatcher to route requests.

`_view`  
The `Yaf_View_Interface` implementation used to render views, lazily initialized on first dispatch.

`_request`  
The request object being dispatched.

`_plugins`  
The list of plugins registered with Yaf_Dispatcher::registerPlugin.

`_instance`  
Static reference to the single dispatcher instance.

`_auto_render`  
Whether the dispatcher automatically renders the view after dispatching. Defaults to `true`.

`_return_response`  
Whether Yaf_Application::run returns the response object instead of sending it directly. Defaults to `false`.

`_instantly_flush`  
Whether the response body is flushed immediately when it is set. Defaults to `true`.

`_default_module`  
The default module name, from the [application.dispatcher.defaultModule](#configuration.yaf.dispatcher.defaultmodule) configuration entry.

`_default_controller`  
The default controller name, from the [application.dispatcher.defaultController](#configuration.yaf.dispatcher.defaultcontroller) configuration entry.

`_default_action`  
The default action name, from the [application.dispatcher.defaultAction](#configuration.yaf.dispatcher.defaultaction) configuration entry.

</div>
