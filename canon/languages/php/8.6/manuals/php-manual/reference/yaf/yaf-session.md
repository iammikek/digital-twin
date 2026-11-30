<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-session.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Session` is a namespaced wrapper around PHP's native session support. It is accessed as a singleton through Yaf_Session::getInstance and works directly on `$_SESSION`: session data written through one interface is visible in the other.

</div>

<div data-wrapper="1" role="class">

Session entries can be accessed and manipulated through property syntax, method calls (Yaf_Session::get, Yaf_Session::set, Yaf_Session::del, Yaf_Session::has), array access (`ArrayAccess`), iteration (`Iterator`) and `count()`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Session

</div>

<div data-wrapper="1" role="class">

Yaf_Session

</div>

<div data-wrapper="1" role="class">

Iterator

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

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

\_session

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_started

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_instance`  

`_session`  

`_started`  

</div>
