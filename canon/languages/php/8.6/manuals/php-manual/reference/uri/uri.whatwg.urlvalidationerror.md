<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri.whatwg.urlvalidationerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Provides details about errors that were detected when parsing a URL with `Uri\WhatWg\Url`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Uri\WhatWg

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

UrlValidationError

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

context

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

Uri\WhatWg\UrlValidationErrorType

</div>

<div data-wrapper="1" role="class">

type

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

failure

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`context`  
The input URL at the point where the error was detected.

`type`  
The type of error.

`failure`  
If `true` the error caused the URL to be rejected as invalid. If `false` the error is a soft error that was automatically corrected during parsing.

</div>
