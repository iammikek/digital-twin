<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/rfc3986/uri/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\Rfc3986\Uri::\_\_construct

Construct the Uri object

# Description

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

public

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

Uri\Rfc3986\Uri::\_\_construct

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

string

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

uri

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

Uri\Rfc3986\Uri

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

null

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

baseUrl

</div>

<div data-wrapper="1" role="Uri\\Rfc3986\\Uri">

null

</div>

Constructs the `Uri\Rfc3986\Uri` object.

# Parameters

`uri`  
URI to parse.

`baseUrl`  
When a `string` is passed, `uri` is applied on `baseUrl`, if `uri` is a relative reference. If either `null` is passed, or `uri` is a not a relative reference, then `baseUrl` doesn't have any effect.

# Errors/Exceptions

# See Also

Uri\Rfc3986\Uri::parse

Uri\Rfc3986\Uri::resolve

Uri\WhatWg\Url::\_\_construct
