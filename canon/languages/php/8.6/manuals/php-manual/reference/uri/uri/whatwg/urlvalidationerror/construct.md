<!-- Source: PHP Documentation, php/doc-en, reference/uri/uri/whatwg/urlvalidationerror/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Uri\WhatWg\UrlValidationError::\_\_construct

Construct a UrlValidationError object

# Description

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

public

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

Uri\WhatWg\UrlValidationError::\_\_construct

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

string

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

context

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

Uri\WhatWg\UrlValidationErrorType

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

type

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

bool

</div>

<div data-wrapper="1" role="Uri\\WhatWg\\UrlValidationError">

failure

</div>

Constructs a `Uri\WhatWg\UrlValidationError` object.

# Parameters

`context`  
The input URL at the point where the error was detected.

`type`  
The type of error.

`failure`  
If `true` the error caused the URL to be rejected as invalid. If `false` the error is a soft error that was automatically corrected during parsing.
