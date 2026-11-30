<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-route-regex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Route_Regex` is the most flexible route among the Yaf built-in routes: it matches the request URI against a regular expression. When the pattern matches, the default module, controller and action are used, and the captured subpatterns are assigned to request parameters through a numeric map.

</div>

<div data-wrapper="1" role="class">

It is similar to `Yaf_Route_Rewrite`, but instead of a human-friendly pattern it takes a full PCRE pattern, which makes it able to express matching rules that the other built-in routes cannot.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Route_Regex

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Regex

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Interface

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

\_route

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_default

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_maps

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_verify

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_route`  

`_default`  

`_maps`  

`_verify`  

</div>
