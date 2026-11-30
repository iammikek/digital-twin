<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-request-http.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Any request from client is initialized as a `Yaf_Request_Http`. you can get the request information like, uri query and post parameters via methods of this class.

</div>

> [!NOTE]
> For security, \$\_GET/\$\_POST are readonly in Yaf, which means if you set a value to these global variables, you can not get it from Yaf_Request_Http::getQuery or Yaf_Request_Http::getPost.
>
> But there do is some usage need such feature, like unit testing. thus Yaf can be built with --enable-yaf-debug, which will allow Yaf read the value user set via script.
>
> in such case, Yaf will throw a E_STRICT warning to remind you about that: Strict Standards: you are running yaf in debug mode

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Request_Http

</div>

<div data-wrapper="1" role="class">

Yaf_Request_Http

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Yaf_Request_Abstract

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`module`  

`controller`  

`action`  

`method`  

`params`  

`language`  

`_exception`  

`_base_uri`  

`uri`  

`dispatched`  

`routed`  

</div>
