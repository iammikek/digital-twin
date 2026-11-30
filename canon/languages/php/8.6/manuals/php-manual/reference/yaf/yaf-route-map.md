<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-route-map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Route_Map` is a built-in route that converts the whole URI endpoint (that part of the URI which comes after the base URI: see Yaf_Request_Abstract::setBaseUri) into a single controller name or action name, depending on the first argument passed to Yaf_Route_Map::\_\_construct. The path segments are joined with underscores:

</div>

<div data-wrapper="1" role="class">

A

</div>

<div data-wrapper="1" role="class">

=\>

</div>

<div data-wrapper="1" role="class">

A

</div>

<div data-wrapper="1" role="class">

A/B/C

</div>

<div data-wrapper="1" role="class">

=\>

</div>

<div data-wrapper="1" role="class">

A_B_C

</div>

<div data-wrapper="1" role="class">

A/B/C/D/E

</div>

<div data-wrapper="1" role="class">

=\>

</div>

<div data-wrapper="1" role="class">

A_B_C_D_E

</div>

<div data-wrapper="1" role="class">

When the mapping goes to a controller name, its first letter is uppercased.

</div>

<div data-wrapper="1" role="class">

If the second argument of Yaf_Route_Map::\_\_construct is specified, only the part of the URI before the delimiter is used for routing, while the part after it is parsed as request parameters (see the example section of Yaf_Route_Map::\_\_construct).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Route_Map

</div>

<div data-wrapper="1" role="class">

Yaf_Route_Map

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

\_ctl_router

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_delimiter

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_ctl_router`  

`_delimiter`  

</div>
