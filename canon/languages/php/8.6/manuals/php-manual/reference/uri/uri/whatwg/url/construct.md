<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/url/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\Url::\_\_construct

Construct the Url object

# Description

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

public

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

Uri\WhatWg\Url::\_\_construct

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

string

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

uri

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

Uri\WhatWg\Url

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

null

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

baseUrl

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

null

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

array

</div>

<div role="Uri\\WhatWg\\Url" data-wrapper="1" role="reference">

softErrors

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\Url">

null

</div>

Constructs the `Uri\WhatWg\Url` object.

# Parameters

`uri`  
A URL string to parse, for instance `https://example.com/foo`. A relative-URL string such as `/foo` is only accepted when `baseUrl` is given.

`baseUrl`  
When a `string` is passed, `uri` is applied on `baseUrl`, if `uri` is a relative-URL string. If either `null` is passed, or `uri` is a not a relative-URL string, then `baseUrl` doesn't have any effect.

`softErrors`  
An `array` to pass a list of `Uri\WhatWg\UrlValidationError` instances by reference to provide extended information about the errors triggered during parsing.

# Errors/Exceptions

# See Also

Uri\WhatWg\Url::parse

Uri\WhatWg\Url::resolve

Uri\Rfc3986\Uri::\_\_construct
