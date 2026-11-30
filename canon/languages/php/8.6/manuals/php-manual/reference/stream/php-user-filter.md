<!-- Source: PHP Documentation, php/doc-en, reference/stream/php-user-filter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Children of this class are passed to `stream_filter_register`. Note that the [\_\_construct](#object.construct) method is not called; instead, php_user_filter::onCreate should be used for initialization.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

php_user_filter

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

filtername

</div>

<div data-wrapper="1" role="class">

""

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

mixed

</div>

<div data-wrapper="1" role="class">

params

</div>

<div data-wrapper="1" role="class">

""

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

stream

</div>

<div data-wrapper="1" role="class">

null

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`filtername`  
Name of the filter registered by `stream_filter_append`.

`params`  

`stream`  

</div>
