<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-registry.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Registry` is a global key-value store. All of its methods are static, which makes it universally accessible, and provides the ability to get or set any custom data from anywhere in your code as necessary.

</div>

<div data-wrapper="1" role="class">

It is typically used to hold objects initialized in the Bootstrap (a database connection, a logger, shared configuration) so that controllers, actions and plugins can retrieve them without passing them around.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Registry

</div>

<div data-wrapper="1" role="class">

Yaf_Registry

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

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

\_entries

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_instance`  

`_entries`  

</div>
